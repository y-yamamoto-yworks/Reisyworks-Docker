"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *


class PropertyStatusSerializer(serializers.ModelSerializer):
    """物件状況"""
    class Meta:
        model = PropertyStatus
        fields = ('id', 'name', 'is_active',)
