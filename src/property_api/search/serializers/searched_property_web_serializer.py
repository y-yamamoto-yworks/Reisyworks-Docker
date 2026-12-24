"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *
from master.serializers import *
from .searched_property_location_serializer import SearchedPropertyLocationSerializer
from .searched_property_picture_serializer import SearchedPropertyPictureSerializer
from .searched_property_department_serializer import SearchedPropertyDepartmentSerializer


class SearchedPropertyWebSerializer(serializers.ModelSerializer):
    """WEB検索物件"""
    property_type = PropertyTypeSerializer(many=False)
    property_status = PropertyStatusSerializer(many=False)
    brokerage_type = BrokerageTypeSerializer(many=False)
    property_location = SearchedPropertyLocationSerializer(many=False)
    structure = StructureSerializer(many=False)
    layout_type = LayoutTypeSerializer(many=False)
    department = SearchedPropertyDepartmentSerializer(many=False)

    top_picture = serializers.SerializerMethodField()

    NON_LAND_FIELDS = (
        'build_year',
        'structure',
        'building_floors',
        'structure_comment',
        'layout_type',
    )

    class Meta:
        model = Property
        fields = (
            'id',
            'oid',
            'idb64',
            'name',
            'property_type',
            'property_status',
            'brokerage_type',
            'property_location',
            'room_no',
            'price',
            'price_text',
            'land_area',
            'land_area_text',
            'total_floor_area',
            'total_floor_area_text',
            'room_area',
            'room_area_text',
            'build_year',
            'structure',
            'building_floors',
            'structure_comment',
            'layout_type',
            'top_picture',
            'web_appeal_copy',
            'department',
        )

    def get_top_picture(self, obj):
        """代表画像情報の取得（自社写真可=True, WEB公開=True）"""
        if not obj.allow_picture:
            return None

        # 所在地画像（prefetched: web_pictures）→ なければ物件画像（prefetched: web_pictures）の先頭1件
        pic = None
        loc_pics = getattr(obj.property_location, 'web_pictures', None)
        if loc_pics:
            pic = loc_pics[0]
        else:
            prop_pics = getattr(obj, 'web_pictures', None)
            if prop_pics:
                pic = prop_pics[0]

        if not pic:
            return None

        return SearchedPropertyPictureSerializer(pic).data

    @classmethod
    def _clean_empty_values(cls, data):
        """不明（id=0）、None、空文字、空リスト・空辞書を再帰的に除外する"""
        if isinstance(data, dict):
            if data.get('id') == 0:
                return None
            cleaned = {}
            for key, value in data.items():
                cleaned_value = cls._clean_empty_values(value)
                if cleaned_value is None or cleaned_value == "" or cleaned_value == [] or cleaned_value == {}:
                    continue
                cleaned[key] = cleaned_value
            return cleaned
        elif isinstance(data, list):
            cleaned_list = []
            for item in data:
                cleaned_item = cls._clean_empty_values(item)
                if cleaned_item is None or cleaned_item == "" or cleaned_item == [] or cleaned_item == {}:
                    continue
                cleaned_list.append(cleaned_item)
            return cleaned_list
        return data

    def to_representation(self, instance):
        data = super().to_representation(instance)

        pt = instance.property_type
        is_land = bool(pt and pt.is_land)
        is_house = bool(pt and pt.is_house)
        is_condo = bool(pt and pt.is_condo)
        is_business = bool(pt and pt.is_business)

        # 分譲マンションのみ：部屋番号（〇〇号室）
        if is_condo:
            if data.get('room_no'):
                data['room_no'] = f"{data['room_no']}号室"
        else:
            data.pop('room_no', None)
            data.pop('room_area', None)
            data.pop('room_area_text', None)

        # 売家・事業用のみ：延床面積
        if not (is_house or is_business):
            data.pop('total_floor_area', None)
            data.pop('total_floor_area_text', None)

        # 土地以外：完成年・構造・建物階数・構造コメント・間取種別
        if is_land:
            for field in self.NON_LAND_FIELDS:
                data.pop(field, None)

        return self._clean_empty_values(data)
