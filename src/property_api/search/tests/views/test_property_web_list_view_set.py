"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from unittest import TestCase
from django.conf import settings
from django.test import Client
from django.urls import reverse
import warnings
from prop_db.models import Company, Property


class PropertyWebListViewSetTest(TestCase):
    """
    WEB公開物件検索ビューセットのテスト
    """
    def setUp(self):
        warnings.simplefilter('ignore')
        self.client = Client()
        self.company = Company.objects.get(pk=settings.COMPANY_ID)
        self.base_url = reverse('search_property_web')

    def _get(self, query=''):
        return self.client.get(
            f'{self.base_url}{query}',
            HTTP_X_API_KEY=self.company.api_key,
        )

    def test_get_view_set(self):
        response = self._get()
        self.assertEqual(response.status_code, 200)
        self.assertIn('count', response.data)
        self.assertIn('list', response.data)

        # 必須公開条件
        for item in response.data['list']:
            prop = Property.objects.get(pk=item['id'])
            self.assertEqual(prop.property_publish_type_id, 10)
            self.assertTrue(prop.is_registered_reins)
            self.assertTrue(prop.allow_ad)
            self.assertTrue(prop.is_publish_web)
            self.assertFalse(prop.is_deleted)
            self.assertFalse(prop.property_location.is_deleted)

        response_invalid = self.client.get(self.base_url, HTTP_X_API_KEY='AABBCCDDEEFF')
        self.assertEqual(response_invalid.status_code, 403)

    def test_get_view_set_with_property_type(self):
        # 単一指定（売土地）
        response = self._get('?pt=10')
        self.assertEqual(response.status_code, 200)
        for item in response.data['list']:
            self.assertEqual(item['property_type']['id'], 10)
            # 土地のみ：完成年・構造・建物階数・間取種別は出力されない
            self.assertNotIn('build_year', item)
            self.assertNotIn('structure', item)
            self.assertNotIn('building_floors', item)
            self.assertNotIn('layout_type', item)

        # 複数指定（売家・分譲マンション）
        response_multi = self._get('?pt=20,21,30,31')
        self.assertEqual(response_multi.status_code, 200)
        for item in response_multi.data['list']:
            self.assertIn(item['property_type']['id'], (20, 21, 30, 31))
            if item['property_type']['id'] in (30, 31) and 'room_no' in item:
                self.assertTrue(item['room_no'].endswith('号室'))

    def test_get_view_set_with_status_and_brokerage(self):
        # 物件状況・媒介種別（複数指定）
        response = self._get('?status=100,110&brk_tp=110,200')
        self.assertEqual(response.status_code, 200)
        for item in response.data['list']:
            self.assertIn(item['property_status']['id'], (100, 110))
            self.assertIn(item['brokerage_type']['id'], (110, 200))

    def test_get_view_set_with_city_and_area(self):
        # 市区町村（京都市上京区）・エリア
        response = self._get('?city=26102&area=26018,26019')
        self.assertEqual(response.status_code, 200)
        for item in response.data['list']:
            loc = item['property_location']
            self.assertEqual(loc['city']['id'], 26102)
            self.assertIn(loc['area']['id'], (26018, 26019))

    def test_get_view_set_with_station(self):
        # 駅（最寄駅1～3のいずれかに一致）
        response = self._get('?stn=1140,1210')
        self.assertEqual(response.status_code, 200)
        for item in response.data['list']:
            prop = Property.objects.select_related('property_location').get(pk=item['id'])
            loc = prop.property_location
            self.assertTrue(
                loc.station1_id in (1140, 1210)
                or loc.station2_id in (1140, 1210)
                or loc.station3_id in (1140, 1210)
            )

    def test_get_view_set_with_build_year_and_room_count(self):
        # 完成年・居室数（下限・上限）
        response = self._get('?l_bld_y=1990&u_bld_y=2020&l_rm=2&u_rm=5')
        self.assertEqual(response.status_code, 200)
        for item in response.data['list']:
            prop = Property.objects.select_related('layout_type').get(pk=item['id'])
            self.assertGreaterEqual(prop.build_year, 1990)
            self.assertLessEqual(prop.build_year, 2020)
            self.assertGreaterEqual(prop.layout_type.room_count, 2)
            self.assertLessEqual(prop.layout_type.room_count, 5)

    def test_get_view_set_with_price_and_areas(self):
        # 価格（円単位）
        response_price = self._get('?l_prc=30000000&u_prc=80000000')
        self.assertEqual(response_price.status_code, 200)
        for item in response_price.data['list']:
            self.assertGreaterEqual(item['price'], 30000000)
            self.assertLessEqual(item['price'], 80000000)

        # 土地面積
        response_land = self._get('?l_la=100&u_la=400')
        self.assertEqual(response_land.status_code, 200)
        for item in response_land.data['list']:
            self.assertGreaterEqual(float(item['land_area']), 100.0)
            self.assertLessEqual(float(item['land_area']), 400.0)

        # 延床面積
        response_floor = self._get('?l_fa=50&u_fa=1500')
        self.assertEqual(response_floor.status_code, 200)
        for item in response_floor.data['list']:
            prop = Property.objects.get(pk=item['id'])
            self.assertGreaterEqual(float(prop.total_floor_area), 50.0)
            self.assertLessEqual(float(prop.total_floor_area), 1500.0)

        # 専有面積
        response_room = self._get('?l_ra=50&u_ra=120')
        self.assertEqual(response_room.status_code, 200)
        for item in response_room.data['list']:
            prop = Property.objects.get(pk=item['id'])
            self.assertGreaterEqual(float(prop.room_area), 50.0)
            self.assertLessEqual(float(prop.room_area), 120.0)

    def test_get_view_set_with_flags(self):
        # オーナーチェンジ
        response_oc = self._get('?own_chg=true')
        self.assertEqual(response_oc.status_code, 200)
        for item in response_oc.data['list']:
            prop = Property.objects.get(pk=item['id'])
            self.assertTrue(prop.is_owner_change)

        # 駐車場有（売家駐車場有 または 分譲マンション駐車場有）
        response_prk = self._get('?prk=true')
        self.assertEqual(response_prk.status_code, 200)
        for item in response_prk.data['list']:
            prop = Property.objects.select_related('condo_parking').get(pk=item['id'])
            self.assertTrue(
                prop.house_parking or (prop.condo_parking and prop.condo_parking.is_attached)
            )

    def test_get_view_set_with_order(self):
        # 価格昇順
        response_asc = self._get('?odr=prc')
        self.assertEqual(response_asc.status_code, 200)
        prices_asc = [item['price'] for item in response_asc.data['list']]
        self.assertEqual(prices_asc, sorted(prices_asc))

        # 価格降順
        response_desc = self._get('?odr=prc_desc')
        self.assertEqual(response_desc.status_code, 200)
        prices_desc = [item['price'] for item in response_desc.data['list']]
        self.assertEqual(prices_desc, sorted(prices_desc, reverse=True))

    def test_get_view_set_with_pagination(self):
        response = self._get('?limit=2&offset=1&odr=prc')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['limit'], 2)
        self.assertEqual(response.data['offset'], 1)
        self.assertLessEqual(len(response.data['list']), 2)

        # next / previous が存在する場合、スキーム・ホストを含まない相対URLであること
        if response.data['next']:
            self.assertTrue(response.data['next'].startswith('/search/property_web/'))
            self.assertNotIn('://', response.data['next'])
        if response.data['previous']:
            self.assertTrue(response.data['previous'].startswith('/search/property_web/'))
            self.assertNotIn('://', response.data['previous'])

