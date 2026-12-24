"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""
from django.conf import settings
from lib.convert import *
from lib.functions import *


class SerializerHelper:
    """シリアライザ用のヘルパークラス"""
    @staticmethod
    def get_property_location_picture_fields():
        """物件所在地画像用の項目"""
        return (
            'id',
            'idb64',
            'property_location_oid',
            'picture_type',
            'thumbnail_file_url',
            'small_file_url',
            'medium_file_url',
            'large_file_url',
            'comment',
        )

    @staticmethod
    def get_property_picture_fields():
        """物件画像用の項目"""
        return (
            'id',
            'idb64',
            'property_location_oid',
            'property_oid',
            'picture_type',
            'thumbnail_file_url',
            'small_file_url',
            'medium_file_url',
            'large_file_url',
            'comment',
        )
