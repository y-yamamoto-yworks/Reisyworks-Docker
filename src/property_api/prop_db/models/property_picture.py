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
from .company import Company
from .property import Property
from .picture_type import PictureType


class PropertyPicture(models.Model):
    """
    物件画像
    """
    id = models.AutoField(_('id'), db_column='id', primary_key=True)

    property_item = models.ForeignKey(
        Property,
        db_column='property_id',
        related_name='property_pictures',
        db_index=True,
        on_delete=models.PROTECT,
        default=0,
    )

    file_name = models.CharField(_('file_name'), db_column='file_name', max_length=255)
    cache_name_thumb = models.CharField(_('cache_name_thumb'), db_column='cache_name_thumb', max_length=255)
    cache_name_s = models.CharField(_('cache_name_s'), db_column='cache_name_s', max_length=255)
    cache_name_m = models.CharField(_('cache_name_m'), db_column='cache_name_m', max_length=255)
    cache_name_l = models.CharField(_('cache_name_l'), db_column='cache_name_l', max_length=255)
    cache_name_org = models.CharField(_('cache_name_org'), db_column='cache_name_org', max_length=255)
    picture_type = models.ForeignKey(
        PictureType,
        db_column='picture_type_id',
        related_name='property_pictures',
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
        db_table = 'property_picture'
        ordering = ['property_item_id', 'priority', 'id']
        verbose_name = _('property_picture')
        verbose_name_plural = _('property_pictures')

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
    def thumbnail_file_url(self):
        """サムネイルファイルのURLの取得"""
        return CacheFileHelper.get_property_image_file_url(
            self.property_item.property_location.file_oid,
            self.file_name,
            self.cache_name_thumb,
            Company.get_instance().water_mark,
            settings.THUMBNAIL_IMAGE_SIZE
        )

    @property
    def small_file_url(self):
        """小キャッシュファイルのURLの取得"""
        url = CacheFileHelper.get_property_image_file_url(
            self.property_item.property_location.file_oid,
            self.file_name,
            self.cache_name_s,
            Company.get_instance().water_mark,
            settings.SMALL_IMAGE_SIZE
        )

        return url

    @property
    def medium_file_url(self):
        """中キャッシュファイルのURLの取得"""
        url = CacheFileHelper.get_property_image_file_url(
            self.property_item.property_location.file_oid,
            self.file_name,
            self.cache_name_m,
            Company.get_instance().water_mark,
            settings.MEDIUM_IMAGE_SIZE
        )

        return url

    @property
    def large_file_url(self):
        """大キャッシュファイルのURLの取得"""
        url = CacheFileHelper.get_property_image_file_url(
            self.property_item.property_location.file_oid,
            self.file_name,
            self.cache_name_l,
            Company.get_instance().water_mark,
            settings.LARGE_IMAGE_SIZE
        )

        return url
