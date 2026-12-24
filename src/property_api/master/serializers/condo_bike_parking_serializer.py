"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *


class CondoBikeParkingSerializer(serializers.ModelSerializer):
    """分譲マンション駐輪場"""
    class Meta:
        model = CondoBikeParking
        fields = ('id', 'name', 'is_attached',)
