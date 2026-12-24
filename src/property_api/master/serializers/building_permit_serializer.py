"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *


class BuildingPermitSerializer(serializers.ModelSerializer):
    """建築確認"""
    class Meta:
        model = BuildingPermit
        fields = ('id', 'name',)
