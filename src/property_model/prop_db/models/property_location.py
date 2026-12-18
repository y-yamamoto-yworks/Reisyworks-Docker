"""
System Name: Reisyworks
Project Name: property_model
Encoding: UTF-8
Copyright (C) 2026 Yasuhiro Yamamoto
"""

import os
import datetime
from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _


class PropertyLocation(models.Model):
    """
    物件所在地
    """
    id = models.AutoField(_('id'), db_column='id', primary_key=True)
    oid = models.CharField(_('oid'), db_column='oid', db_index=True, unique=True, max_length=50)
    file_oid = models.CharField(_('file_oid'), db_column='file_oid', db_index=True, unique=True, max_length=50)
    name = models.CharField(_('name'), db_column='name', max_length=100, db_index=True, null=True, blank=True)
    property_location_type_id = models.IntegerField(_('property_location_type_id'), db_column='property_location_type_id', db_index=True, default=0)
    hide_search_map = models.BooleanField(_('hide_search_map'), db_column='hide_search_map', db_index=True, default=False)
    postal_code = models.CharField(_('postal_code'), db_column='postal_code', max_length=10, null=True, blank=True)
    pref_id = models.IntegerField(_('pref_id'), db_column='pref_id', db_index=True, default=0)
    city_id = models.IntegerField(_('city_id'), db_column='city_id', db_index=True, default=0)
    town_address = models.CharField(_('town_address'), db_column='town_address', max_length=255, null=True, blank=True)
    town_name = models.CharField(_('town_name'), db_column='town_name', max_length=100, null=True, blank=True)
    house_no = models.CharField(_('house_no'), db_column='house_no', max_length=100, null=True, blank=True)
    building_name = models.CharField(_('building_name'), db_column='building_name', max_length=100, db_index=True, null=True, blank=True)
    building_kana = models.CharField(_('building_kana'), db_column='building_kana', max_length=100, db_index=True, null=True, blank=True)
    building_no = models.CharField(_('building_no'), db_column='building_no', max_length=100, null=True, blank=True)
    lat = models.FloatField(_('lat'), db_column='lat', db_index=True, default=0)
    lng = models.FloatField(_('lng'), db_column='lng', db_index=True, default=0)
    area_id = models.IntegerField(_('area_id'), db_column='area_id', db_index=True, default=0)
    elementary_school_id = models.IntegerField(_('elementary_school_id'), db_column='elementary_school_id', db_index=True, default=0)
    elementary_school_distance = models.IntegerField(_('elementary_school_distance'), db_column='elementary_school_distance', default=0)
    junior_high_school_id = models.IntegerField(_('junior_high_school_id'), db_column='junior_high_school_id', db_index=True, default=0)
    junior_high_school_distance = models.IntegerField(_('junior_high_school_distance'), db_column='junior_high_school_distance', default=0)
    around_comment = models.CharField(_('around_comment'), db_column='around_comment', max_length=100, null=True, blank=True)
    arrival_type_id1 = models.IntegerField(_('arrival_type_id1'), db_column='arrival_type_id1', default=0)
    station_id1 = models.IntegerField(_('station_id1'), db_column='station_id1', db_index=True, default=0)
    station_time1 = models.IntegerField(_('station_time1'), db_column='station_time1', default=0)
    bus_stop1 = models.CharField(_('bus_stop1'), db_column='bus_stop1', max_length=50, null=True, blank=True)
    bus_stop_time1 = models.IntegerField(_('bus_stop_time1'), db_column='bus_stop_time1', default=0)
    arrival_type_id2 = models.IntegerField(_('arrival_type_id2'), db_column='arrival_type_id2', default=0)
    station_id2 = models.IntegerField(_('station_id2'), db_column='station_id2', db_index=True, default=0)
    station_time2 = models.IntegerField(_('station_time2'), db_column='station_time2', default=0)
    bus_stop2 = models.CharField(_('bus_stop2'), db_column='bus_stop2', max_length=50, null=True, blank=True)
    bus_stop_time2 = models.IntegerField(_('bus_stop_time2'), db_column='bus_stop_time2', default=0)
    arrival_type_id3 = models.IntegerField(_('arrival_type_id3'), db_column='arrival_type_id3', default=0)
    station_id3 = models.IntegerField(_('station_id3'), db_column='station_id3', db_index=True, default=0)
    station_time3 = models.IntegerField(_('station_time3'), db_column='station_time3', default=0)
    bus_stop3 = models.CharField(_('bus_stop3'), db_column='bus_stop3', max_length=50, null=True, blank=True)
    bus_stop_time3 = models.IntegerField(_('bus_stop_time3'), db_column='bus_stop_time3', default=0)
    other_transportation = models.CharField(_('other_transportation'), db_column='other_transportation', max_length=100, null=True, blank=True)
    road_frontage_type_id = models.IntegerField(_('road_frontage_type_id'), db_column='road_frontage_type_id', default=0)
    road_direction_id1 = models.IntegerField(_('road_direction_id1'), db_column='road_direction_id1', default=0)
    road_type_id1 = models.IntegerField(_('road_type_id1'), db_column='road_type_id1', default=0)
    road_width1 = models.DecimalField(_('road_width1'), db_column='road_width1', default=0, max_digits=3, decimal_places=1)
    road_frontage1 = models.DecimalField(_('road_frontage1'), db_column='road_frontage1', default=0, max_digits=3, decimal_places=1)
    road_direction_id2 = models.IntegerField(_('road_direction_id2'), db_column='road_direction_id2', default=0)
    road_type_id2 = models.IntegerField(_('road_type_id2'), db_column='road_type_id2', default=0)
    road_width2 = models.DecimalField(_('road_width2'), db_column='road_width2', default=0, max_digits=3, decimal_places=1)
    road_frontage2 = models.DecimalField(_('road_frontage2'), db_column='road_frontage2', default=0, max_digits=3, decimal_places=1)
    road_direction_id3 = models.IntegerField(_('road_direction_id3'), db_column='road_direction_id3', default=0)
    road_type_id3 = models.IntegerField(_('road_type_id3'), db_column='road_type_id3', default=0)
    road_width3 = models.DecimalField(_('road_width3'), db_column='road_width3', default=0, max_digits=3, decimal_places=1)
    road_frontage3 = models.DecimalField(_('road_frontage3'), db_column='road_frontage3', default=0, max_digits=3, decimal_places=1)
    road_direction_id4 = models.IntegerField(_('road_direction_id4'), db_column='road_direction_id4', default=0)
    road_type_id4 = models.IntegerField(_('road_type_id4'), db_column='road_type_id4', default=0)
    road_width4 = models.DecimalField(_('road_width4'), db_column='road_width4', default=0, max_digits=3, decimal_places=1)
    road_frontage4 = models.DecimalField(_('road_frontage4'), db_column='road_frontage4', default=0, max_digits=3, decimal_places=1)
    city_planning_id = models.IntegerField(_('city_planning_id'), db_column='city_planning_id', default=0)
    zoning_id = models.IntegerField(_('zoning_id'), db_column='zoning_id', default=0)
    zoning_comment = models.CharField(_('zoning_comment'), db_column='zoning_comment', max_length=100, null=True, blank=True)
    special_use_district = models.CharField(_('special_use_district'), db_column='special_use_district', max_length=255, null=True, blank=True)
    other_regulation = models.CharField(_('other_regulation'), db_column='other_regulation', max_length=255, null=True, blank=True)
    building_coverage_ratio = models.DecimalField(_('building_coverage_ratio'), db_column='building_coverage_ratio', default=0, max_digits=5, decimal_places=2)
    building_coverage_ratio_comment = models.CharField(_('building_coverage_ratio_comment'), db_column='building_coverage_ratio_comment', max_length=100, null=True, blank=True)
    floor_area_ratio = models.DecimalField(_('floor_area_ratio'), db_column='floor_area_ratio', default=0, max_digits=5, decimal_places=2)
    floor_area_ratio_comment = models.CharField(_('floor_area_ratio_comment'), db_column='floor_area_ratio_comment', max_length=100, null=True, blank=True)
    terrain_id = models.IntegerField(_('terrain_id'), db_column='terrain_id', default=0)
    property_location_note = models.TextField(_('property_location_note'), db_column='property_location_note', max_length=2000, null=True, blank=True)
    created_at = models.DateTimeField(_('created_at'), db_column='created_at', default=timezone.now)
    created_user_id = models.IntegerField(_('created_user_id'), db_column='created_user_id', db_index=True, default=0)
    updated_at = models.DateTimeField(_('updated_at'), db_column='updated_at', default=timezone.now)
    updated_user_id = models.IntegerField(_('updated_user_id'), db_column='updated_user_id', db_index=True, default=0)
    is_deleted = models.BooleanField(_('is_deleted'), db_column='is_deleted', db_index=True, default=False)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'property_location'
        ordering = ['id']
        verbose_name = _('property_location')
        verbose_name_plural = _('property_locations')

