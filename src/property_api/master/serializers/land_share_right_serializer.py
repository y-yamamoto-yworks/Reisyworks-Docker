"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *


class LandShareRightSerializer(serializers.ModelSerializer):
    """敷地権"""
    class Meta:
        model = LandShareRight
        fields = ('id', 'name',)
