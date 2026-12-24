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
    path('departments/', DepartmentViewSet.as_view({'get': 'list'}), name='company_departments'),
    path('staffs/', StaffViewSet.as_view({'get': 'list'}), name='company_staffs'),
    path('staffs/<int:department_id>', StaffViewSet.as_view({'get': 'list'}), name='company_staffs'),
    path('', CompanyViewSet.as_view({'get': 'retrieve'}), name='company_detail'),
]
