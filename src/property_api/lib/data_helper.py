"""
System Name: Reisyworks
Project Name: property_api
Encoding: UTF-8
Copyright (C) 2020 - 2026 Yasuhiro Yamamoto
"""
from django.conf import settings
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.utils import timezone
from Crypto.Util.Padding import pad, unpad
from lib.convert import *
from lib.functions import *


class DataHelper:
    """データヘルパークラス"""
    """
    所在地関連
    """
    @staticmethod
    def get_address_text(pref, city, town_address, house_no, building_no):
        ans = None
        if pref:
            if pref.id != 0 and city:
                ans = xstr(pref.name)
                if city:
                    if city.id != 0:
                        ans += xstr(city.name)
                        ans += xstr(town_address)
                        ans += xstr(house_no)
                        if building_no:
                            ans += ' ' + xstr(building_no)
        return ans

    @staticmethod
    def get_area_text(area):
        ans = None
        if area:
            if area.id != 0:
                ans = area.name
        return ans

    @staticmethod
    def get_nearest_station_text(arrival_type, station, station_time, bus_stop, bus_stop_time):
        ans = None
        if station:
            if station.id != 0:
                ans = xstr(station.railway.name) + ' ' + xstr(station.name)
                ans += '駅まで' + xstr(arrival_type.name)
                ans += xstr(station_time) + '分'
                if xint(arrival_type.id) == 2:
                    ans += '（バス停 ' + xstr(bus_stop)
                    if xint(bus_stop_time) > 0:
                        ans += 'まで徒歩' + xstr(bus_stop_time) + '分'
                    ans += '）'
        return ans

    """
    物件関連
    """
    @staticmethod
    def get_build_year_month_text(build_year, build_month):
        ans = None
        if build_year:
            ans = xstr(build_year) + '年'
            if build_month:
                ans += xstr(build_month) + '月'
            ans += '築'
        return ans

    @staticmethod
    def get_structure_text(structure, comment=None):
        ans = None
        if structure:
            if structure.id != 0:
                ans = structure.name
                if comment:
                    ans += '（{0}）'.format(comment)

        return ans

    @staticmethod
    def get_school_text(school):
        ans = None
        if school:
            if school.id != 0:
                ans = school.name
        return ans

    @staticmethod
    def get_school_distance_text(school, distance):
        ans = None
        if school:
            if school.id != 0 and distance > 0:
                ans = '{0}m'.format(distance)
        return ans

    @staticmethod
    def get_staff_text(staff):
        ans = None
        if staff:
            if staff.id != 0:
                ans = staff.last_name
                if staff.department.id != 0:
                    ans += "（{0}）".format(staff.department.department_name)
        return ans

    @staticmethod
    def get_direction_text(direction):
        ans = None
        if direction:
            if direction.id != 0:
                ans = direction.name
        return ans

    @staticmethod
    def get_land_area_text(land_area):
        return float_normalize(xfloat(area))

    @staticmethod
    def get_balcony_type_text(balcony_type):
        ans = None
        if balcony_type:
            if 0 < balcony_type.id < 90:
                ans = balcony_type.name
        return ans

    @staticmethod
    def get_balcony_area_text(balcony_type, area):
        ans = None
        if balcony_type:
            if balcony_type.id != 0:
                ans = float_normalize(xfloat(area))
        return ans

    @staticmethod
    def get_layout_type_text(layout_type):
        ans = None
        if layout_type:
            if layout_type.id != 0:
                ans = layout_type.name
        return ans

    @staticmethod
    def get_layout_detail_text(room):
        """間取詳細テキストの取得"""
        ans = None

        if room:
            # 洋室
            if room.western_style_room1 > 0:
                ans = DataHelper.__add_layout_room('洋', room.western_style_room1, ans)
            if room.western_style_room2 > 0:
                ans = DataHelper.__add_layout_room('洋', room.western_style_room2, ans)
            if room.western_style_room3 > 0:
                ans = DataHelper.__add_layout_room('洋', room.western_style_room3, ans)
            if room.western_style_room4 > 0:
                ans = DataHelper.__add_layout_room('洋', room.western_style_room4, ans)
            if room.western_style_room5 > 0:
                ans = DataHelper.__add_layout_room('洋', room.western_style_room5, ans)
            if room.western_style_room6 > 0:
                ans = DataHelper.__add_layout_room('洋', room.western_style_room6, ans)
            if room.western_style_room7 > 0:
                ans = DataHelper.__add_layout_room('洋', room.western_style_room7, ans)
            if room.western_style_room8 > 0:
                ans = DataHelper.__add_layout_room('洋', room.western_style_room8, ans)
            if room.western_style_room9 > 0:
                ans = DataHelper.__add_layout_room('洋', room.western_style_room9, ans)
            if room.western_style_room10 > 0:
                ans = DataHelper.__add_layout_room('洋', room.western_style_room10, ans)

            # 和室
            if room.japanese_style_room1 > 0:
                ans = DataHelper.__add_layout_room('和', room.japanese_style_room1, ans)
            if room.japanese_style_room2 > 0:
                ans = DataHelper.__add_layout_room('和', room.japanese_style_room2, ans)
            if room.japanese_style_room3 > 0:
                ans = DataHelper.__add_layout_room('和', room.japanese_style_room3, ans)
            if room.japanese_style_room4 > 0:
                ans = DataHelper.__add_layout_room('和', room.japanese_style_room4, ans)
            if room.japanese_style_room5 > 0:
                ans = DataHelper.__add_layout_room('和', room.japanese_style_room5, ans)
            if room.japanese_style_room6 > 0:
                ans = DataHelper.__add_layout_room('和', room.japanese_style_room6, ans)
            if room.japanese_style_room7 > 0:
                ans = DataHelper.__add_layout_room('和', room.japanese_style_room7, ans)
            if room.japanese_style_room8 > 0:
                ans = DataHelper.__add_layout_room('和', room.japanese_style_room8, ans)
            if room.japanese_style_room9 > 0:
                ans = DataHelper.__add_layout_room('和', room.japanese_style_room9, ans)
            if room.japanese_style_room10 > 0:
                ans = DataHelper.__add_layout_room('和', room.japanese_style_room10, ans)

            # キッチン
            if room.kitchen_type1.notation:
                ans = DataHelper.__add_layout_room(room.kitchen_type1.notation, room.kitchen1, ans)
            if room.kitchen_type2.notation:
                ans = DataHelper.__add_layout_room(room.kitchen_type1.notation, room.kitchen2, ans)
            if room.kitchen_type3.notation:
                ans = DataHelper.__add_layout_room(room.kitchen_type1.notation, room.kitchen3, ans)

            # その他スペース
            space = None

            # 納戸
            if room.store_room1 > 0:
                space = DataHelper.__add_layout_space('納戸', room.store_room1, space)
            if room.store_room2 > 0:
                space = DataHelper.__add_layout_space('納戸', room.store_room2, space)
            if room.store_room3 > 0:
                space = DataHelper.__add_layout_space('納戸', room.store_room3, space)

            # ロフト
            if room.loft1 > 0:
                space = DataHelper.__add_layout_space('ロフト', room.loft1, space)
            if room.loft2 > 0:
                space = DataHelper.__add_layout_space('ロフト', room.loft2, space)

            # サンルーム
            if room.sun_room1 > 0:
                space = DataHelper.__add_layout_space('サンルーム', room.sun_room1, space)
            if room.sun_room2 > 0:
                space = DataHelper.__add_layout_space('サンルーム', room.sun_room2, space)

            if space:
                ans += ' + {0}'.format(space)

        return ans

    @staticmethod
    def __add_layout_room(type_name, area, target):
        # 洋室・和室・キッチン
        ans = target
        if area > 0:
            if ans:
                ans += '×'
            else:
                ans = ''

            ans += '{0}{1}帖'.format(type_name, float_normalize(xfloat(area)))

        return ans

    @staticmethod
    def __add_layout_space(type_name, area, target):
        # 洋室・和室・キッチン以外
        ans = target
        if area > 0:
            if ans:
                ans += '・'
            else:
                ans = ''

            ans += '{0}{1}帖'.format(type_name, float_normalize(xfloat(area)))

        return ans

    @staticmethod
    def get_equipments_text(equipments):
        ans = ''
        if equipments:
            for item in equipments:
                if not item.is_remained:
                    if ans != '':
                        ans += '・'
                    ans += item.equipment.name

        if ans == '':
            ans = None
        return ans

    @staticmethod
    def get_equipments_short_text(equipments):
        ans = ''
        if equipments:
            for item in equipments:
                if not item.is_remained:
                    if ans != '':
                        ans += '・'
                    ans += item.equipment.short_name

        if ans == '':
            ans = None
        return ans
