"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2026 Yasuhiro Yamamoto
"""

from django.urls import include, path
from django.views.generic import TemplateView
from .views import *

urlpatterns = [
    path('property_web/', PropertyWebListViewSet.as_view({'get': 'list'}), name='search_property_web'),

    path('', TemplateView.as_view(template_name='404.html'), name='search_index'),
]
