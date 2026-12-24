"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *


class BrokerageTypeSerializer(serializers.ModelSerializer):
    """媒介種別"""
    class Meta:
        model = BrokerageType
        fields = ('id', 'name', 'short_name', 'is_own', 'is_direct', 'is_seller', 'is_agent',)
