"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *
from .company_serializer import CompanySerializer


class DepartmentSerializer(serializers.ModelSerializer):
    """部署"""

    class Meta:
        model = Department
        fields = (
            'id',
            'idb64',
            'department_name',
            'postal_code',
            'address',
            'tel',
            'fax',
            'mail',
        )
