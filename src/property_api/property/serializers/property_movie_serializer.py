"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *
from master.serializers import *


class PropertyMovieSerializer(serializers.ModelSerializer):
    """物件動画"""
    movie_type = MovieTypeSerializer(many=False)

    class Meta:
        model = PropertyMovie
        fields = (
            'id',
            'idb64',
            'property_location_oid',
            'property_oid',
            'movie_type',
            'file_url',
            'comment',
        )
