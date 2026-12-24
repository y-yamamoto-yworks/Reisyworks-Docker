"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *


class BestUseSerializer(serializers.ModelSerializer):
    """最適用途"""
    class Meta:
        model = BestUse
        fields = ('id', 'name',)
