"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *


class LayoutTypeSerializer(serializers.ModelSerializer):
    """間取種別"""
    class Meta:
        model = LayoutType
        fields = ('id', 'name', 'room_count',)
