"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *
from master.serializers import *


class PropertyLocationFacilitySerializer(serializers.ModelSerializer):
    """物件周辺施設"""
    facility = FacilitySerializer(many=False)

    class Meta:
        model = PropertyLocationFacility
        fields = (
            'id',
            'idb64',
            'facility',
            'facility_name',
            'distance',
        )
