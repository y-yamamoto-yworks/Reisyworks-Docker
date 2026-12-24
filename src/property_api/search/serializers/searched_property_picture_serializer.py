"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from master.serializers import PictureTypeSerializer


class SearchedPropertyPictureSerializer(serializers.Serializer):
    """検索物件代表画像"""
    picture_type = PictureTypeSerializer(many=False)
    thumbnail_file_url = serializers.CharField(read_only=True)
    small_file_url = serializers.CharField(read_only=True)
    medium_file_url = serializers.CharField(read_only=True)
    large_file_url = serializers.CharField(read_only=True)
    comment = serializers.CharField(read_only=True)
