"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from django.db.models import Q
from lib.url_param_helper import UrlParamHelper


class SearchConditions(object):
    """WEB物件検索条件"""
    def __init__(self, *args, **kwargs):
        self.property_types = None       # 物件種別ID（複数指定可）
        self.property_statuses = None    # 物件状況ID（複数指定可）
        self.brokerage_types = None      # 媒介種別ID（複数指定可）
        self.cities = None               # 市区町村ID（複数指定可）
        self.areas = None                # エリアID（複数指定可）
        self.stations = None             # 駅ID（複数指定可）
        self.lower_build_year = None     # 完成年（下限）
        self.upper_build_year = None     # 完成年（上限）
        self.lower_room_count = None     # 居室数（下限）
        self.upper_room_count = None     # 居室数（上限）
        self.lower_price = None          # 価格（下限：円単位）
        self.upper_price = None          # 価格（上限：円単位）
        self.lower_land_area = None      # 土地面積（下限）
        self.upper_land_area = None      # 土地面積（上限）
        self.lower_floor_area = None     # 延床面積（下限）
        self.upper_floor_area = None     # 延床面積（上限）
        self.lower_room_area = None      # 専有面積（下限）
        self.upper_room_area = None      # 専有面積（上限）
        self.is_owner_change = False     # オーナーチェンジ
        self.with_parking = False        # 駐車場有
        self.odr = None                  # 並び順

        super().__init__(*args, **kwargs)

    def set_conditions(self, url_params):
        """URLパラメータ（クエリストリング）の条件設定"""
        self.property_types = UrlParamHelper.get_id_array_param('pt', url_params)
        self.property_statuses = UrlParamHelper.get_id_array_param('status', url_params)
        self.brokerage_types = UrlParamHelper.get_id_array_param('brk_tp', url_params)
        self.cities = UrlParamHelper.get_id_array_param('city', url_params)
        self.areas = UrlParamHelper.get_id_array_param('area', url_params)
        self.stations = UrlParamHelper.get_id_array_param('stn', url_params)
        self.lower_build_year = UrlParamHelper.get_int_param('l_bld_y', url_params)
        self.upper_build_year = UrlParamHelper.get_int_param('u_bld_y', url_params)
        self.lower_room_count = UrlParamHelper.get_int_param('l_rm', url_params)
        self.upper_room_count = UrlParamHelper.get_int_param('u_rm', url_params)
        self.lower_price = UrlParamHelper.get_int_param('l_prc', url_params)
        self.upper_price = UrlParamHelper.get_int_param('u_prc', url_params)
        self.lower_land_area = UrlParamHelper.get_float_param('l_la', url_params)
        self.upper_land_area = UrlParamHelper.get_float_param('u_la', url_params)
        self.lower_floor_area = UrlParamHelper.get_float_param('l_fa', url_params)
        self.upper_floor_area = UrlParamHelper.get_float_param('u_fa', url_params)
        self.lower_room_area = UrlParamHelper.get_float_param('l_ra', url_params)
        self.upper_room_area = UrlParamHelper.get_float_param('u_ra', url_params)
        self.is_owner_change = UrlParamHelper.get_bool_param('own_chg', url_params)
        self.with_parking = UrlParamHelper.get_bool_param('prk', url_params)
        self.odr = url_params.get('odr', None)

    def get_query_conditions(self):
        """ORM用の抽出条件（Qオブジェクト）を生成"""
        conditions = Q(
            property_publish_type_id=10,
            is_registered_reins=True,
            allow_ad=True,
            is_publish_web=True,
            is_deleted=False,
            property_location__is_deleted=False,
        )

        # 物件種別
        if self.property_types:
            conditions.add(Q(property_type_id__in=self.property_types), Q.AND)

        # 物件状況
        if self.property_statuses:
            conditions.add(Q(property_status_id__in=self.property_statuses), Q.AND)

        # 媒介種別
        if self.brokerage_types:
            conditions.add(Q(brokerage_type_id__in=self.brokerage_types), Q.AND)

        # 市区町村
        if self.cities:
            conditions.add(Q(property_location__city_id__in=self.cities), Q.AND)

        # エリア
        if self.areas:
            conditions.add(Q(property_location__area_id__in=self.areas), Q.AND)

        # 駅（最寄駅1～3のいずれか）
        if self.stations:
            conditions.add(
                Q(property_location__station1_id__in=self.stations)
                | Q(property_location__station2_id__in=self.stations)
                | Q(property_location__station3_id__in=self.stations),
                Q.AND,
            )

        # 完成年（土地以外を対象にする場合は build_year > 0 かつ範囲指定）
        if self.lower_build_year is not None:
            conditions.add(Q(build_year__gte=self.lower_build_year), Q.AND)
        if self.upper_build_year is not None:
            conditions.add(Q(build_year__lte=self.upper_build_year), Q.AND)

        # 居室数
        if self.lower_room_count is not None:
            conditions.add(Q(layout_type__room_count__gte=self.lower_room_count), Q.AND)
        if self.upper_room_count is not None:
            conditions.add(Q(layout_type__room_count__lte=self.upper_room_count), Q.AND)

        # 価格（円単位 ※万円単位にする場合は * 10000 に変更）
        if self.lower_price is not None:
            conditions.add(Q(price__gte=self.lower_price), Q.AND)
        if self.upper_price is not None:
            conditions.add(Q(price__lte=self.upper_price), Q.AND)

        # 土地面積
        if self.lower_land_area is not None:
            conditions.add(Q(land_area__gte=self.lower_land_area), Q.AND)
        if self.upper_land_area is not None:
            conditions.add(Q(land_area__lte=self.upper_land_area), Q.AND)

        # 延床面積
        if self.lower_floor_area is not None:
            conditions.add(Q(total_floor_area__gte=self.lower_floor_area), Q.AND)
        if self.upper_floor_area is not None:
            conditions.add(Q(total_floor_area__lte=self.upper_floor_area), Q.AND)

        # 専有面積
        if self.lower_room_area is not None:
            conditions.add(Q(room_area__gte=self.lower_room_area), Q.AND)
        if self.upper_room_area is not None:
            conditions.add(Q(room_area__lte=self.upper_room_area), Q.AND)

        # オーナーチェンジ
        if self.is_owner_change:
            conditions.add(Q(is_owner_change=True), Q.AND)

        # 駐車場有（売家駐車場有 / 分譲マンション駐車場有）
        if self.with_parking:
            conditions.add(
                Q(house_parking=True) | Q(condo_parking__is_attached=True),
                Q.AND,
            )

        return conditions

    def get_order_by(self):
        """並び順の取得"""
        if self.odr == 'prc':
            return ['price', '-updated_at', '-id']
        elif self.odr == 'prc_desc':
            return ['-price', '-updated_at', '-id']
        elif self.odr == 'build':
            return ['-build_year', '-build_month', '-id']
        elif self.odr == 'new_arr':
            return ['-created_at', '-id']
        return ['-updated_at', '-id']
