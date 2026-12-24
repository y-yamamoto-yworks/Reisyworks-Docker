"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""

from rest_framework import serializers
from prop_db.models import *
from master.serializers import *
from .property_location_facility_serializer import PropertyLocationFacilitySerializer
from .property_location_picture_serializer import PropertyLocationPictureSerializer


class PropertyLocationSerializer(serializers.ModelSerializer):
    """物件所在地"""
    pref = PrefSerializer(many=False)
    city = CitySerializer(many=False)
    area = AreaSerializer(many=False)
    elementary_school = ElementarySchoolSerializer(many=False)
    junior_high_school = JuniorHighSchoolSerializer(many=False)
    arrival_type1 = ArrivalTypeSerializer(many=False)
    station1 = StationSerializer(many=False)
    arrival_type2 = ArrivalTypeSerializer(many=False)
    station2 = StationSerializer(many=False)
    arrival_type3 = ArrivalTypeSerializer(many=False)
    station3 = StationSerializer(many=False)
    road_frontage_type = RoadFrontageTypeSerializer(many=False)
    road_direction1 = DirectionSerializer(many=False)
    road_type1 = RoadTypeSerializer(many=False)
    road_direction2 = DirectionSerializer(many=False)
    road_type2 = RoadTypeSerializer(many=False)
    road_direction3 = DirectionSerializer(many=False)
    road_type3 = RoadTypeSerializer(many=False)
    road_direction4 = DirectionSerializer(many=False)
    road_type4 = RoadTypeSerializer(many=False)
    city_planning = CityPlanningSerializer(many=False)
    zoning = ZoningSerializer(many=False)
    terrain = TerrainSerializer(many=False)

    facilities = PropertyLocationFacilitySerializer(many=True)
    pictures = PropertyLocationPictureSerializer(many=True)

    class Meta:
        model = PropertyLocation
        fields = (
            'id',
            'oid',
            'idb64',
            'postal_code',
            'address',
            'pref',
            'city',
            'town_address',
            'house_no',
            'building_name',
            'building_no',
            'area',
            'lat',
            'lng',
            'elementary_school',
            'elementary_school_distance',
            'junior_high_school',
            'junior_high_school_distance',
            'nearest_station1',
            'arrival_type1',
            'station1',
            'station_time1',
            'bus_stop1',
            'bus_stop_time1',
            'nearest_station2',
            'arrival_type2',
            'station2',
            'station_time2',
            'bus_stop2',
            'bus_stop_time2',
            'nearest_station3',
            'arrival_type3',
            'station3',
            'station_time3',
            'bus_stop3',
            'bus_stop_time3',
            'other_transportation',
            'road_frontage_type',
            'road_text1',
            'road_direction1',
            'road_type1',
            'road_width1',
            'road_frontage1',
            'road_text2',
            'road_direction2',
            'road_type2',
            'road_width2',
            'road_frontage2',
            'road_text3',
            'road_direction3',
            'road_type3',
            'road_width3',
            'road_frontage3',
            'road_text4',
            'road_direction4',
            'road_type4',
            'road_width4',
            'road_frontage4',
            'city_planning',
            'zoning',
            'zoning_comment',
            'special_use_district',
            'other_regulation',
            'building_coverage_ratio',
            'building_coverage_ratio_comment',
            'floor_area_ratio',
            'floor_area_ratio_comment',
            'terrain',
            'facilities',
            'pictures',
        )
