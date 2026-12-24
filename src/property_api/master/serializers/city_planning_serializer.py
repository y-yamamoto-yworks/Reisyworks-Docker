"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *


class CityPlanningSerializer(serializers.ModelSerializer):
    """都市計画"""
    class Meta:
        model = CityPlanning
        fields = ('id', 'name',)
