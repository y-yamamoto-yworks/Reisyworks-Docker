"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *
from master.serializers import *


class PropertyEquipmentSerializer(serializers.ModelSerializer):
    """物件設備"""
    equipment = EquipmentSerializer(many=False)

    class Meta:
        model = PropertyEquipment
        fields = (
            'id',
            'idb64',
            'equipment',
        )
