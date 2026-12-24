"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import Department


class SearchedPropertyDepartmentSerializer(serializers.ModelSerializer):
    """検索物件担当部署"""
    class Meta:
        model = Department
        fields = ('id', 'department_name',)
