"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from lib.serializer_helper import SerializerHelper
from prop_db.models import *
from master.serializers import *


class PropertyLocationPictureSerializer(serializers.ModelSerializer):
    """物件所在地画像"""
    picture_type = PictureTypeSerializer(many=False)

    class Meta:
        model = PropertyLocationPicture
        fields = SerializerHelper.get_property_location_picture_fields()
