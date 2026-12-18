"""
System Name: Reisyworks
Project Name: property_model
Encoding: UTF-8
Copyright (C) 2026 Yasuhiro Yamamoto
"""

from django.contrib.auth.admin import UserAdmin
from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import Area
from .models import ArrivalType
from .models import User
from .models import BalconyType
from .models import BestUse
from .models import BrokerageType
from .models import BuildingPermit
from .models import BusinessUseType
from .models import City
from .models import CityArea
from .models import CityElementarySchool
from .models import CityJuniorHighSchool
from .models import CityPlanning
from .models import CommissionType
from .models import Company
from .models import ConditionalLand
from .models import CondoBikeParking
from .models import CondoCaretakerType
from .models import CondoManagement
from .models import CondoParking
from .models import Department
from .models import Direction
from .models import ElementarySchool
from .models import Equipment
from .models import EquipmentCategory
from .models import Facility
from .models import FileType
from .models import HandoverType
from .models import JuniorHighSchool
from .models import KitchenType
from .models import LandAreaType
from .models import LandCategory
from .models import LandCondition
from .models import LandRight
from .models import LandShareRight
from .models import LayoutType
from .models import MovieType
from .models import Nlupa
from .models import PanoramaType
from .models import PictureType
from .models import PostalCode
from .models import Pref
from .models import PrivateRoadType
from .models import Property
from .models import PropertyFile
from .models import PropertyLocation
from .models import PropertyLocationFacility
from .models import PropertyLocationPicture
from .models import PropertyLocationType
from .models import PropertyMovie
from .models import PropertyPanorama
from .models import PropertyPicture
from .models import PropertyPublishType
from .models import PropertyStatus
from .models import PropertyType
from .models import Railway
from .models import RoadFrontageType
from .models import RoadType
from .models import RoomAreaType
from .models import SetbackType
from .models import Staff
from .models import Station
from .models import Structure
from .models import Terrain
from .models import Zoning


@admin.register(User)
class AdminUserAdmin(UserAdmin):
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        (_('Personal info'), {'fields': (
            'last_name',
            'first_name',
            'email',
            'staff_id'
        )}),
        (_('Permissions'), {'fields': (
            'is_active',
            'is_staff',
            'is_superuser',
            'is_company',
            'is_company_admin',
            'groups',
            'user_permissions'
        )}),
        (_('Important dates'), {'fields': ('last_login', 'date_joined')}),
    )
    list_display = ('username', 'email', 'last_name', 'first_name', 'is_staff')
    search_fields = ('username', 'first_name', 'last_name', 'email')
    filter_horizontal = ('groups', 'user_permissions')


admin.site.register(Area)
admin.site.register(ArrivalType)
admin.site.register(BalconyType)
admin.site.register(BestUse)
admin.site.register(BrokerageType)
admin.site.register(BuildingPermit)
admin.site.register(BusinessUseType)
admin.site.register(City)
admin.site.register(CityArea)
admin.site.register(CityElementarySchool)
admin.site.register(CityJuniorHighSchool)
admin.site.register(CityPlanning)
admin.site.register(CommissionType)
admin.site.register(Company)
admin.site.register(ConditionalLand)
admin.site.register(CondoBikeParking)
admin.site.register(CondoCaretakerType)
admin.site.register(CondoManagement)
admin.site.register(CondoParking)
admin.site.register(Department)
admin.site.register(Direction)
admin.site.register(ElementarySchool)
admin.site.register(Equipment)
admin.site.register(EquipmentCategory)
admin.site.register(Facility)
admin.site.register(FileType)
admin.site.register(HandoverType)
admin.site.register(JuniorHighSchool)
admin.site.register(KitchenType)
admin.site.register(LandAreaType)
admin.site.register(LandCategory)
admin.site.register(LandCondition)
admin.site.register(LandRight)
admin.site.register(LandShareRight)
admin.site.register(LayoutType)
admin.site.register(MovieType)
admin.site.register(Nlupa)
admin.site.register(PanoramaType)
admin.site.register(PictureType)
admin.site.register(PostalCode)
admin.site.register(Pref)
admin.site.register(PrivateRoadType)
admin.site.register(Property)
admin.site.register(PropertyFile)
admin.site.register(PropertyLocation)
admin.site.register(PropertyLocationFacility)
admin.site.register(PropertyLocationPicture)
admin.site.register(PropertyLocationType)
admin.site.register(PropertyMovie)
admin.site.register(PropertyPanorama)
admin.site.register(PropertyPicture)
admin.site.register(PropertyPublishType)
admin.site.register(PropertyStatus)
admin.site.register(PropertyType)
admin.site.register(Railway)
admin.site.register(RoadFrontageType)
admin.site.register(RoadType)
admin.site.register(RoomAreaType)
admin.site.register(SetbackType)
admin.site.register(Staff)
admin.site.register(Station)
admin.site.register(Structure)
admin.site.register(Terrain)
admin.site.register(Zoning)
