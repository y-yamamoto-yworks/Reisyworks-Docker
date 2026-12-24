"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *
from master.serializers import *


class PropertyPanoramaSerializer(serializers.ModelSerializer):
    """物件パノラマ"""
    panorama_type = PanoramaTypeSerializer(many=False)

    class Meta:
        model = PropertyPanorama
        fields = (
            'id',
            'idb64',
            'property_location_oid',
            'property_oid',
            'panorama_type',
            'file_url',
            'comment',
        )
