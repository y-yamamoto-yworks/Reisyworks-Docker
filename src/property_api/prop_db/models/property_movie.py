"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2026 Yasuhiro Yamamoto
"""

from django.conf import settings
from django.db import models
from django.db.models import Q
from django.utils import timezone
from django.utils.translation import gettext_lazy as _
from lib.convert import *
from lib.functions import *
from lib.cache_file_helper import CacheFileHelper
from .property import Property
from .movie_type import MovieType


class PropertyMovie(models.Model):
    """
    物件動画
    """
    id = models.AutoField(_('id'), db_column='id', primary_key=True)

    property_item = models.ForeignKey(
        Property,
        db_column='property_id',
        related_name='property_movies',
        db_index=True,
        on_delete=models.PROTECT,
        default=0,
    )

    file_name = models.CharField(_('file_name'), db_column='file_name', max_length=255)
    cache_name = models.CharField(_('cache_name'), db_column='cache_name', max_length=255)
    movie_type = models.ForeignKey(
        MovieType,
        db_column='movie_type_id',
        related_name='property_movies',
        db_index=True,
        on_delete=models.PROTECT,
        default=0,
    )
    is_publish_web = models.BooleanField(_('is_publish_web'), db_column='is_publish_web', db_index=True, default=True)
    comment = models.CharField(_('comment'), db_column='comment', max_length=50, null=True, blank=True)
    note = models.CharField(_('note'), db_column='note', max_length=255, null=True, blank=True)
    priority = models.IntegerField(_('priority'), db_column='priority', db_index=True, default=100)

    created_at = models.DateTimeField(_('created_at'), db_column='created_at', default=timezone.now)
    updated_at = models.DateTimeField(_('updated_at'), db_column='updated_at', default=timezone.now)
    is_deleted = models.BooleanField(_('is_deleted'), db_column='is_deleted', db_index=True, default=False)

    class Meta:
        managed = False
        db_table = 'property_movie'
        ordering = ['property_item_id', 'priority', 'id']
        verbose_name = _('property_movie')
        verbose_name_plural = _('property_movies')

    def __str__(self):
        return self.file_name

    @property
    def idb64(self):
        return base64_decode_id(self.pk)

    @property
    def property_location_oid(self):
        return self.property_item.property_location.oid

    @property
    def property_oid(self):
        return self.property_item.oid

    @property
    def file_url(self):
        """キャッシュファイルのURLの取得"""
        url = CacheFileHelper.get_property_movie_file_url(
            self.property_item.property_location.file_oid,
            self.file_name,
            self.cache_name,
        )

        return url
