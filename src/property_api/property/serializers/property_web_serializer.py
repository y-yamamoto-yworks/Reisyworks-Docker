"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *
from master.serializers import *
from company.serializers import *
from .property_location_serializer import PropertyLocationSerializer
from .property_equipment_serializer import PropertyEquipmentSerializer
from .property_picture_serializer import PropertyPictureSerializer
from .property_movie_serializer import PropertyMovieSerializer
from .property_panorama_serializer import PropertyPanoramaSerializer


class PropertyWebSerializer(serializers.ModelSerializer):
    """WEB公開物件"""
    property_location = PropertyLocationSerializer(many=False)
    property_type = PropertyTypeSerializer(many=False)
    property_status = PropertyStatusSerializer(many=False)
    brokerage_type = BrokerageTypeSerializer(many=False)
    handover_type = HandoverTypeSerializer(many=False)
    land_area_type = LandAreaTypeSerializer(many=False)
    private_road_type = PrivateRoadTypeSerializer(many=False)
    setback_type = SetbackTypeSerializer(many=False)
    land_category = LandCategorySerializer(many=False)
    current_land_category = LandCategorySerializer(many=False)
    nlupa = NlupaSerializer(many=False)
    land_right = LandRightSerializer(many=False)
    conditional_land = ConditionalLandSerializer(many=False)
    best_use = BestUseSerializer(many=False)
    structure = StructureSerializer(many=False)
    layout_type = LayoutTypeSerializer(many=False)
    property_condition = PropertyConditionSerializer(many=False)
    room_area_type = RoomAreaTypeSerializer(many=False)
    balcony_type = BalconyTypeSerializer(many=False)
    condo_parking = CondoParkingSerializer(many=False)
    condo_bike_parking = CondoBikeParkingSerializer(many=False)
    land_share_right = LandShareRightSerializer(many=False)
    condo_management = CondoManagementSerializer(many=False)
    condo_caretaker_type = CondoCaretakerTypeSerializer(many=False)
    business_use_type = BusinessUseTypeSerializer(many=False)
    department = DepartmentSerializer(many=False)

    equipments = PropertyEquipmentSerializer(many=True)
    pictures = PropertyPictureSerializer(many=True)
    movies = PropertyMovieSerializer(many=True)
    panoramas = PropertyPanoramaSerializer(many=True)

    # 分譲マンション以外のみの項目
    NON_CONDO_FIELDS = (
        'private_road_type',
        'private_road_area',
        'private_road_comment',
        'setback_type',
        'setback_area',
        'setback_comment',
        'land_category',
        'current_land_category',
        'land_category_comment',
        'nlupa',
        'land_right',
        'land_right_comment',
    )

    # 土地のみの項目
    LAND_ONLY_FIELDS = (
        'conditional_land',
        'conditional_land_note',
        'best_use',
        'main_facility',
    )

    # 土地以外のみの項目
    NON_LAND_FIELDS = (
        'structure',
        'structure_comment',
        'build_year',
        'build_month',
        'build_year_month_text',
        'building_floors',
        'building_undergrounds',
        'is_terraced_house',
        'building_rooms',
        'is_non_rebuildable',
        'layout_type',
        'layout_detail_text',
        'layout_comment',
        'property_condition',
        'property_condition_comment',
        'is_owner_change',
    )

    # 売家・事業用のみの項目
    HOUSE_OR_BUSINESS_FIELDS = (
        'total_floor_area',
        'total_floor_area_text',
        'first_floor_area',
        'second_floor_area',
        'third_floor_area',
        'other_floor_area',
    )

    # 売家のみの項目
    HOUSE_ONLY_FIELDS = (
        'house_parking',
        'house_parking_comment',
    )

    # 分譲マンションのみの項目
    CONDO_ONLY_FIELDS = (
        'room_area_type',
        'room_area',
        'room_area_text',
        'balcony_type',
        'balcony_area',
        'balcony_area_text',
        'room_no',
        'room_floor',
        'condo_parking',
        'condo_parking_comment',
        'condo_bike_parking',
        'condo_bike_parking_comment',
        'maintenance_fee',
        'maintenance_fee_comment',
        'reserve_fund',
        'reserve_fund_comment',
        'land_share_right',
        'land_share_right_ratio',
        'land_share_right_comment',
        'construction_company',
        'management_company',
        'condo_management',
        'condo_caretaker_type',
        'condo_management_comment',
    )

    # 事業用のみの項目
    BUSINESS_ONLY_FIELDS = (
        'business_use_type',
        'business_use_comment',
        'business_use_yield_note',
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
            'price',
            'price_text',
            'price_comment',
            'handover_type',
            'handover_comment',
            'contribution',
            'contribution_comment',
            'land_area_type',
            'land_area',
            'land_area_text',
            'land_area_comment',
            'private_road_type',
            'private_road_area',
            'private_road_comment',
            'setback_type',
            'setback_area',
            'setback_comment',
            'land_category',
            'current_land_category',
            'land_category_comment',
            'nlupa',
            'land_right',
            'land_right_comment',
            'conditional_land',
            'conditional_land_note',
            'best_use',
            'main_facility',
            'structure',
            'structure_comment',
            'build_year',
            'build_month',
            'build_year_month_text',
            'building_floors',
            'building_undergrounds',
            'is_terraced_house',
            'building_rooms',
            'is_non_rebuildable',
            'layout_type',
            'layout_detail_text',
            'layout_comment',
            'property_condition',
            'property_condition_comment',
            'is_owner_change',
            'total_floor_area',
            'total_floor_area_text',
            'first_floor_area',
            'second_floor_area',
            'third_floor_area',
            'other_floor_area',
            'house_parking',
            'house_parking_comment',
            'room_area_type',
            'room_area',
            'room_area_text',
            'balcony_type',
            'balcony_area',
            'balcony_area_text',
            'room_no',
            'room_floor',
            'condo_parking',
            'condo_parking_comment',
            'condo_bike_parking',
            'condo_bike_parking_comment',
            'maintenance_fee',
            'maintenance_fee_comment',
            'reserve_fund',
            'reserve_fund_comment',
            'land_share_right',
            'land_share_right_ratio',
            'land_share_right_comment',
            'construction_company',
            'management_company',
            'condo_management',
            'condo_caretaker_type',
            'condo_management_comment',
            'sale_building_rooms',
            'sale_lower_price',
            'sale_lower_price_text',
            'sale_upper_price',
            'sale_upper_price_text',
            'sale_lower_most_price_range',
            'sale_lower_most_price_range_text',
            'sale_upper_most_price_range',
            'sale_upper_most_price_range_text',
            'sale_most_price_range_rooms',
            'business_use_type',
            'business_use_comment',
            'business_use_yield_note',
            'equipments',
            'pictures',
            'movies',
            'panoramas',
            'web_appeal_copy',
            'web_appeal',
            'web_note',
            'department',
        )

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

        # 物件種別による項目の除外
        remove_fields = []
        if is_condo:
            remove_fields.extend(self.NON_CONDO_FIELDS)
        else:
            remove_fields.extend(self.CONDO_ONLY_FIELDS)

        if is_land:
            remove_fields.extend(self.NON_LAND_FIELDS)
        else:
            remove_fields.extend(self.LAND_ONLY_FIELDS)

        if not (is_house or is_business):
            remove_fields.extend(self.HOUSE_OR_BUSINESS_FIELDS)

        if not is_house:
            remove_fields.extend(self.HOUSE_ONLY_FIELDS)

        if not is_business:
            remove_fields.extend(self.BUSINESS_ONLY_FIELDS)

        for field in remove_fields:
            data.pop(field, None)

        # 所在地側：分譲マンション・事業用以外は建物名・棟名を除外、allow_picture=False なら画像を除外
        loc = data.get('property_location')
        if isinstance(loc, dict):
            if not (is_condo or is_business):
                loc.pop('building_name', None)
                loc.pop('building_no', None)
            if not instance.allow_picture:
                loc.pop('pictures', None)

        return self._clean_empty_values(data)
