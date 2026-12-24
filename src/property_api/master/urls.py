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
    path('areas/<int:city_id>', AreaViewSet.as_view({'get': 'list'}), name='master_areas'),
    path('arrival_types/', ArrivalTypeViewSet.as_view({'get': 'list'}), name='master_arrival_types'),
    path('balcony_types/', BalconyTypeViewSet.as_view({'get': 'list'}), name='master_balcony_types'),
    path('best_uses/', BestUseViewSet.as_view({'get': 'list'}), name='master_best_uses'),
    path('brokerage_types/', BrokerageTypeViewSet.as_view({'get': 'list'}), name='master_brokerage_types'),
    path('building_permits/', BuildingPermitViewSet.as_view({'get': 'list'}), name='master_building_permits'),
    path('business_use_types/', BusinessUseTypeViewSet.as_view({'get': 'list'}), name='master_business_use_types'),
    path('cities/<int:pref_id>', CityViewSet.as_view({'get': 'list'}), name='master_cities'),
    path('city_plannings/', CityPlanningViewSet.as_view({'get': 'list'}), name='master_city_plannings'),
    path('commission_types/', CommissionTypeViewSet.as_view({'get': 'list'}), name='master_commission_types'),
    path('conditional_lands/', ConditionalLandViewSet.as_view({'get': 'list'}), name='master_conditional_lands'),
    path('condo_bike_parkings/', CondoBikeParkingViewSet.as_view({'get': 'list'}), name='master_condo_bike_parkings'),
    path('condo_caretaker_types/', CondoCaretakerTypeViewSet.as_view({'get': 'list'}), name='master_condo_caretaker_types'),
    path('condo_managements/', CondoManagementViewSet.as_view({'get': 'list'}), name='master_condo_managements'),
    path('condo_parkings/', CondoParkingViewSet.as_view({'get': 'list'}), name='master_condo_parkings'),
    path('directions/', DirectionViewSet.as_view({'get': 'list'}), name='master_directions'),
    path('elementary_schools/<int:city_id>', ElementarySchoolViewSet.as_view({'get': 'list'}), name='master_elementary_schools'),
    path('equipment_categories/', EquipmentCategoryViewSet.as_view({'get': 'list'}), name='master_equipment_categories'),
    path('equipments/', EquipmentViewSet.as_view({'get': 'list'}), name='master_equipments'),
    path('facilities/', FacilityViewSet.as_view({'get': 'list'}), name='master_facilities'),
    path('file_types/', FileTypeViewSet.as_view({'get': 'list'}), name='master_file_types'),
    path('handover_types/', HandoverTypeViewSet.as_view({'get': 'list'}), name='master_handover_types'),
    path('junior_high_schools/<int:city_id>', JuniorHighSchoolViewSet.as_view({'get': 'list'}), name='master_junior_high_schools'),
    path('kitchen_types/', KitchenTypeViewSet.as_view({'get': 'list'}), name='master_kitchen_types'),
    path('land_area_types/', LandAreaTypeViewSet.as_view({'get': 'list'}), name='master_land_area_types'),
    path('land_categories/', LandCategoryViewSet.as_view({'get': 'list'}), name='master_land_categories'),
    path('land_conditions/', LandConditionViewSet.as_view({'get': 'list'}), name='master_land_conditions'),
    path('land_rights/', LandRightViewSet.as_view({'get': 'list'}), name='master_land_rights'),
    path('land_share_rights/', LandShareRightViewSet.as_view({'get': 'list'}), name='master_land_share_rights'),
    path('layout_types/', LayoutTypeViewSet.as_view({'get': 'list'}), name='master_layout_types'),
    path('movie_types/', MovieTypeViewSet.as_view({'get': 'list'}), name='master_movie_types'),
    path('nlupas/', NlupaViewSet.as_view({'get': 'list'}), name='master_nlupas'),
    path('panorama_types/', PanoramaTypeViewSet.as_view({'get': 'list'}), name='master_panorama_types'),
    path('picture_types/', PictureTypeViewSet.as_view({'get': 'list'}), name='master_picture_types'),
    path('prefs/', PrefViewSet.as_view({'get': 'list'}), name='master_prefs'),
    path('private_road_types/', PrivateRoadTypeViewSet.as_view({'get': 'list'}), name='master_private_road_types'),
    path('property_conditions/', PropertyConditionViewSet.as_view({'get': 'list'}), name='master_property_conditions'),
    path('property_location_types/', PropertyLocationTypeViewSet.as_view({'get': 'list'}), name='master_property_location_types'),
    path('property_publish_types/', PropertyPublishTypeViewSet.as_view({'get': 'list'}), name='master_property_publish_types'),
    path('property_statuses/', PropertyStatusViewSet.as_view({'get': 'list'}), name='master_property_statuses'),
    path('property_types/', PropertyTypeViewSet.as_view({'get': 'list'}), name='master_property_types'),
    path('railways/', RailwayViewSet.as_view({'get': 'list'}), name='master_railways'),
    path('road_frontage_types/', RoadFrontageTypeViewSet.as_view({'get': 'list'}), name='master_road_frontage_types'),
    path('road_types/', RoadTypeViewSet.as_view({'get': 'list'}), name='master_road_types'),
    path('room_area_types/', RoomAreaTypeViewSet.as_view({'get': 'list'}), name='master_room_area_types'),
    path('setback_types/', SetbackTypeViewSet.as_view({'get': 'list'}), name='master_setback_types'),
    path('stations/<int:railway_id>', StationViewSet.as_view({'get': 'list'}), name='master_stations'),
    path('structures/', StructureViewSet.as_view({'get': 'list'}), name='master_structures'),
    path('terrains/', TerrainViewSet.as_view({'get': 'list'}), name='master_terrains'),
    path('zonings/', ZoningViewSet.as_view({'get': 'list'}), name='master_zonings'),

    path('', TemplateView.as_view(template_name='404.html'), name='master_index'),
]
