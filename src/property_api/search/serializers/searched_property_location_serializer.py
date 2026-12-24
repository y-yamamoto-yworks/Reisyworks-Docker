"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *
from master.serializers import *


class SearchedPropertyLocationSerializer(serializers.ModelSerializer):
    """検索物件所在地"""
    pref = PrefSerializer(many=False)
    city = CitySerializer(many=False)
    area = AreaSerializer(many=False)

    class Meta:
        model = PropertyLocation
        fields = (
            'pref',
            'city',
            'postal_code',
            'address',
            'area',
            'nearest_station1',
            'nearest_station2',
            'nearest_station3',
            'other_transportation',
        )
