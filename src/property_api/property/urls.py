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
    path('property_web/<str:oid>', PropertyWebViewSet.as_view({'get': 'retrieve'}), name='property_web_detail'),

    path('', TemplateView.as_view(template_name='404.html'), name='property_index'),
]
