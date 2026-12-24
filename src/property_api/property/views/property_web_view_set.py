"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import viewsets
from rest_framework.exceptions import PermissionDenied
from django.db.models import Q
from lib.api_helper import ApiHelper
from prop_db.models import *
from property.serializers import PropertyWebSerializer


class PropertyWebViewSet(viewsets.ReadOnlyModelViewSet):
    """WEB公開物件"""
    def retrieve(self, request, *args, **kwargs):
        if not ApiHelper.check_key(request):
            raise PermissionDenied("Permission denied")

        oid = kwargs['oid']

        conditions = Q(
            oid=oid,
            property_publish_type_id=10,
            is_registered_reins=True,
            allow_ad=True,
            is_publish_web=True,
            is_deleted=False,
            property_location__is_deleted=False,
        )

        self.queryset = Property.objects.filter(conditions)
        self.serializer_class = PropertyWebSerializer
        self.lookup_field = 'oid'

        return super().retrieve(request, args, kwargs)
