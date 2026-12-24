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


class PropertyPictureSerializer(serializers.ModelSerializer):
    """物件画像"""
    picture_type = PictureTypeSerializer(many=False)

    class Meta:
        model = PropertyPicture
        fields = SerializerHelper.get_property_picture_fields()
