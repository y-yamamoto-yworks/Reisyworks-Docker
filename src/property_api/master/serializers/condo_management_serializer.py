"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *


class CondoManagementSerializer(serializers.ModelSerializer):
    """管理形態"""
    class Meta:
        model = CondoManagement
        fields = ('id', 'name',)
