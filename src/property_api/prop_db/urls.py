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
    path('', TemplateView.as_view(template_name='404.html'), name='prop_db_index'),
]
