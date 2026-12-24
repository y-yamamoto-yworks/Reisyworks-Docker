"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *


class RailwaySerializer(serializers.ModelSerializer):
    """鉄道沿線"""
    class Meta:
        model = Railway
        fields = ('id', 'idb64', 'name', 'short_name', )
