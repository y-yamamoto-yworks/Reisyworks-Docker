"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *


class PropertyTypeSerializer(serializers.ModelSerializer):
    """物件種別"""
    class Meta:
        model = PropertyType
        fields = ('id', 'name', 'short_name', 'is_land', 'is_house', 'is_condo', 'is_business', 'is_new',)
