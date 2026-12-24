"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *


class RoadTypeSerializer(serializers.ModelSerializer):
    """道路種別"""
    class Meta:
        model = RoadType
        fields = ('id', 'name',)
