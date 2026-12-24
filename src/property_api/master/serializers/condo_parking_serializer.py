"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *


class CondoParkingSerializer(serializers.ModelSerializer):
    """分譲マンション駐車場"""
    class Meta:
        model = CondoParking
        fields = ('id', 'name', 'is_attached',)
