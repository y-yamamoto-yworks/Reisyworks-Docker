"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from django.db.models import Prefetch
from rest_framework import viewsets
from rest_framework.exceptions import PermissionDenied
from lib.api_helper import ApiHelper
from common.pagination import ListApiPagination
from prop_db.models import Property, PropertyLocationPicture, PropertyPicture
from search.models import SearchConditions
from search.serializers import SearchedPropertyWebSerializer


class PropertyWebListViewSet(viewsets.ReadOnlyModelViewSet):
    """WEB公開物件検索リスト"""
    pagination_class = ListApiPagination
    serializer_class = SearchedPropertyWebSerializer

    def list(self, request, *args, **kwargs):
        if not ApiHelper.check_key(request):
            raise PermissionDenied("Permission denied")

        conditions = SearchConditions()
        conditions.set_conditions(request.query_params)

        loc_pic_prefetch = Prefetch(
            'property_location__property_location_pictures',
            queryset=PropertyLocationPicture.objects.select_related('picture_type').filter(
                is_publish_web=True,
                is_deleted=False,
            ).order_by('priority', 'picture_type__priority', 'id'),
            to_attr='web_pictures',
        )

        prop_pic_prefetch = Prefetch(
            'property_pictures',
            queryset=PropertyPicture.objects.select_related('picture_type').filter(
                is_publish_web=True,
                is_deleted=False,
            ).order_by('priority', 'picture_type__priority', 'id'),
            to_attr='web_pictures',
        )

        self.queryset = (
            Property.objects.select_related(
                'property_type',
                'property_status',
                'brokerage_type',
                'property_location',
                'property_location__pref',
                'property_location__city',
                'property_location__area',
                'property_location__arrival_type1',
                'property_location__station1',
                'property_location__station1__railway',
                'property_location__arrival_type2',
                'property_location__station2',
                'property_location__station2__railway',
                'property_location__arrival_type3',
                'property_location__station3',
                'property_location__station3__railway',
                'structure',
                'layout_type',
                'department',
            )
            .prefetch_related(loc_pic_prefetch, prop_pic_prefetch)
            .filter(conditions.get_query_conditions())
            .order_by(*conditions.get_order_by())
        )

        return super().list(request, args, kwargs)
