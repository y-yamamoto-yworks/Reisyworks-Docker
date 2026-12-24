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


class PropertyWebViewSetTest(TestCase):
    """
    WEB公開物件ビューセットのテスト
    """
    def setUp(self):
        warnings.simplefilter('ignore')
        self.client = Client()
        self.company = Company.objects.get(pk=settings.COMPANY_ID)
        self.property_item = Property.objects.filter(
            property_publish_type_id=10,
            is_registered_reins=True,
            allow_ad=True,
            is_publish_web=True,
            is_deleted=False,
            property_location__is_deleted=False,
        ).first()

    def test_get_view_set(self):
        self.assertIsNotNone(self.property_item)
        url = reverse(
            'property_web_detail',
            args=[
                self.property_item.oid,
            ],
        )

        response = self.client.get(url, HTTP_X_API_KEY=self.company.api_key)
        self.assertEqual(response.status_code, 200)
        data = response.data
        self.assertEqual(data['name'], self.property_item.name)

        response_invalid = self.client.get(url, HTTP_X_API_KEY='AABBCCDDEEFF')
        self.assertEqual(response_invalid.status_code, 403)

    def test_get_view_set_not_published(self):
        private_property = Property.objects.filter(
            is_deleted=False,
        ).exclude(
            property_publish_type_id=10,
            is_registered_reins=True,
            allow_ad=True,
            is_publish_web=True,
        ).first()
        if private_property:
            url = reverse(
                'property_web_detail',
                args=[
                    private_property.oid,
                ],
            )
            response = self.client.get(url, HTTP_X_API_KEY=self.company.api_key)
            self.assertEqual(response.status_code, 404)
