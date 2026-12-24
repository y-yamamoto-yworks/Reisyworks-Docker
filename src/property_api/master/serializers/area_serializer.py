"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *
from .pref_serializer import PrefSerializer


class AreaSerializer(serializers.ModelSerializer):
    """エリア"""
    pref = PrefSerializer(many=False)

    class Meta:
        model = Area
        fields = ('id', 'idb64', 'name', 'lat', 'lng', 'pref',)
