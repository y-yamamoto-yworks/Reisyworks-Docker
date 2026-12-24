"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *


class FacilitySerializer(serializers.ModelSerializer):
    """周辺施設"""
    class Meta:
        model = Facility
        fields = ('id', 'name',)
