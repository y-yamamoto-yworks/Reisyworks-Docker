"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *


class PrivateRoadTypeSerializer(serializers.ModelSerializer):
    """私道種別"""
    class Meta:
        model = PrivateRoadType
        fields = ('id', 'name',)
