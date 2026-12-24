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
from prop_db.models import Company


class StaffViewSetTest(TestCase):
    """
    スタッフビューセットのテスト
    """
    def setUp(self):
        warnings.simplefilter('ignore')
        self.client = Client()
        self.company = Company.objects.get(pk=settings.COMPANY_ID)

    def test_get_view_set(self):
        url = reverse(
            'company_staffs',
        )
        response = self.client.get(url, HTTP_X_API_KEY=self.company.api_key)
        self.assertEqual(response.status_code, 200)
        staff_list = response.data['list']
        self.assertEqual(staff_list[0]['full_name'], '売買 太郎')

    def test_get_view_set_with_department(self):
        url = reverse(
            'company_staffs',
            args=[
                1,      # 本店
            ],
        )
        response = self.client.get(url, HTTP_X_API_KEY=self.company.api_key)
        self.assertEqual(response.status_code, 200)
        staff_list = response.data['list']
        self.assertEqual(staff_list[0]['full_name'], '売買 太郎')

        response_invalid = self.client.get(url, HTTP_X_API_KEY='AABBCCDDEEFF')
        self.assertEqual(response_invalid.status_code, 403)
