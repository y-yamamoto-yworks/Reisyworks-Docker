"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *


class StructureSerializer(serializers.ModelSerializer):
    """構造"""
    class Meta:
        model = Structure
        fields = ('id', 'name', 'short_name', )
