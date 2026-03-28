# -*- coding: utf-8 -*-
"""
禄命法八字排盘算法模块
使用 lunar-python 真实万年历库
支持公历、农历、干支三种输入方式
处理真太阳时、节气换柱、子时跨日等规则

禄命法纳音五行12长生表:
纳音五行长生口诀：木长生于亥，火长生于寅，金长生于巳，水土长生于申（阳顺行，禄命法纳音不分阴阳，统一顺排）。

纳音五行	长生	沐浴	冠带	临官	帝旺	衰	病	死	墓	绝	胎	养
木          亥    子    丑    寅    卯    辰    巳    午    未    申    酉    戌
火          寅    卯    辰    巳    午    未    申    酉    戌    亥    子    丑
金          巳    午    未    申    酉    戌    亥    子    丑    寅    卯    辰
水          申    酉    戌    亥    子    丑    寅    卯    辰    巳    午    未
土          申    酉    戌    亥    子    丑    寅    卯    辰    巳    午    未

吉凶划分：
四贵（吉）: 长生、帝旺、墓、胎
四平（平）: 冠带、临官、养、衰
四凶（凶）: 沐浴、病、死、绝
"""

import datetime
from typing import Optional, Dict, Any, Tuple
from lunar_python import Lunar, Solar

# 导入星曜计算模块
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from 星曜计算 import (
    get_sun_position,
    get_moon_position,
    calculate_minggong_guolao,
    calculate_shengong_guolao,
)


class BaziCalculator:
    """八字排盘计算器（基于真实万年历）"""

    NAYIN_WUXING = {
        "海中金": "金",
        "炉中火": "火",
        "大林木": "木",
        "路旁土": "土",
        "剑锋金": "金",
        "山头火": "火",
        "涧下水": "水",
        "城头土": "土",
        "白蜡金": "金",
        "杨柳木": "木",
        "井泉水": "水",
        "屋上土": "土",
        "霹雳火": "火",
        "松柏木": "木",
        "长流水": "水",
        "砂石金": "金",
        "山下火": "火",
        "平地木": "木",
        "壁上土": "土",
        "金箔金": "金",
        "覆灯火": "火",
        "天河水": "水",
        "大驿土": "土",
        "钗钏金": "金",
        "桑柘木": "木",
        "大溪水": "水",
        "砂石土": "土",
        "天上火": "火",
        "石榴木": "木",
        "大海水": "水",
        "泉中水": "水",
    }

    NAYIN_CHANGSHENG = {"木": "亥", "火": "寅", "金": "巳", "水": "申", "土": "申"}

    CHANGSHENG_12 = [
        "长生",
        "沐浴",
        "冠带",
        "临官",
        "帝旺",
        "衰",
        "病",
        "死",
        "墓",
        "绝",
        "胎",
        "养",
    ]

    ZHI_INDEX = {
        "子": 0,
        "丑": 1,
        "寅": 2,
        "卯": 3,
        "辰": 4,
        "巳": 5,
        "午": 6,
        "未": 7,
        "申": 8,
        "酉": 9,
        "戌": 10,
        "亥": 11,
    }

    JI_XIONG = {
        "长生": "吉",
        "帝旺": "吉",
        "墓": "吉",
        "胎": "吉",
        "冠带": "平",
        "临官": "平",
        "养": "平",
        "衰": "平",
        "沐浴": "凶",
        "病": "凶",
        "死": "凶",
        "绝": "凶",
    }

    GAN_NAYIN = {
        "甲": "大林木",
        "乙": "大林木",
        "丙": "山头火",
        "丁": "山头火",
        "戊": "城头土",
        "己": "城头土",
        "庚": "剑锋金",
        "辛": "剑锋金",
        "壬": "涧下水",
        "癸": "涧下水",
    }

    ZHI_LIST = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]

    GAN_LIST = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]

    HOUR_ZHI_NUM = {
        "子": 1,
        "丑": 2,
        "寅": 3,
        "卯": 4,
        "辰": 5,
        "巳": 6,
        "午": 7,
        "未": 8,
        "申": 9,
        "酉": 10,
        "戌": 11,
        "亥": 12,
    }

    WUHUTUN = {
        "甲": "丙",
        "乙": "戊",
        "丙": "庚",
        "丁": "壬",
        "戊": "甲",
        "己": "丙",
        "庚": "戊",
        "辛": "庚",
        "壬": "壬",
        "癸": "甲",
    }

    def __init__(self):
        pass

    def calculate_from_solar(
        self,
        year: int,
        month: int,
        day: int,
        hour: int = 12,
        minute: int = 0,
        longitude: float = 120.0,
        use_true_solar: bool = True,
    ) -> Dict[str, Any]:
        """
        从公历日期计算八字

        参数:
            year: 年
            month: 月
            day: 日
            hour: 时
            minute: 分
            longitude: 出生地经度
            use_true_solar: 是否使用真太阳时
        """
        solar = Solar.fromYmdHms(year, month, day, hour, minute, 0)
        return self._calculate(solar, longitude, use_true_solar)

    def calculate_from_lunar(
        self,
        year: int,
        month: int,
        day: int,
        hour: int = 12,
        minute: int = 0,
        is_leap_month: bool = False,
        longitude: float = 120.0,
        use_true_solar: bool = True,
    ) -> Dict[str, Any]:
        """
        从农历日期计算八字

        参数:
            year: 农历年
            month: 农历月
            day: 农历日
            hour: 时
            minute: 分
            is_leap_month: 是否闰月
            longitude: 出生地经度
            use_true_solar: 是否使用真太阳时
        """
        if is_leap_month:
            lunar = Lunar.fromYmdHms(year, month + 100, day, hour, minute, 0)
        else:
            lunar = Lunar.fromYmdHms(year, month, day, hour, minute, 0)
        solar = lunar.getSolar()
        return self._calculate(solar, longitude, use_true_solar)

    def calculate_from_ganzhi(
        self, year_ganzhi: str, month_ganzhi: str, day_ganzhi: str, hour_ganzhi: str
    ) -> Dict[str, Any]:
        """
        从干支计算八字（仅返回干支信息）
        """
        return {
            "year": year_ganzhi,
            "month": month_ganzhi,
            "day": day_ganzhi,
            "hour": hour_ganzhi,
            "year_nayin": self._get_nayin(year_ganzhi),
            "month_nayin": self._get_nayin(month_ganzhi),
            "day_nayin": self._get_nayin(day_ganzhi),
            "hour_nayin": self._get_nayin(hour_ganzhi),
            "year_yinyang": self._get_yinyang(year_ganzhi[0]),
            "month_yinyang": self._get_yinyang(month_ganzhi[0]),
            "day_yinyang": self._get_yinyang(day_ganzhi[0]),
            "hour_yinyang": self._get_yinyang(hour_ganzhi[0]),
            "solar_term": "未知",
            "leap_month": False,
            "true_solar_time": "未知",
            "lunar_date": "未知",
            "solar_date": "未知",
            "zodiac": "未知",
            "ten_gods": {
                "year_gan": "年主",
                "month_gan": self._get_ten_god(year_ganzhi[0], month_ganzhi[0]),
                "day_gan": self._get_ten_god(year_ganzhi[0], day_ganzhi[0]),
                "hour_gan": self._get_ten_god(year_ganzhi[0], hour_ganzhi[0]),
                "year_zhi": "年主",
                "month_zhi": self._get_ten_god(year_ganzhi[0], month_ganzhi[1]),
                "day_zhi": self._get_ten_god(year_ganzhi[0], day_ganzhi[1]),
                "hour_zhi": self._get_ten_god(year_ganzhi[0], hour_ganzhi[1]),
            },
            "nayin_changsheng": {
                "year": self._get_changsheng_info(year_ganzhi, year_ganzhi[1]),
                "month": self._get_changsheng_info(month_ganzhi, month_ganzhi[1]),
                "day": self._get_changsheng_info(day_ganzhi, day_ganzhi[1]),
                "hour": self._get_changsheng_info(hour_ganzhi, hour_ganzhi[1]),
            },
            "nian_gan_changsheng": {
                "month_zhi": self._get_changsheng_by_gan(
                    year_ganzhi[0], month_ganzhi[1]
                ),
                "day_zhi": self._get_changsheng_by_gan(year_ganzhi[0], day_ganzhi[1]),
                "hour_zhi": self._get_changsheng_by_gan(year_ganzhi[0], hour_ganzhi[1]),
            },
        }

    def _calculate(
        self, solar: Solar, longitude: float, use_true_solar: bool
    ) -> Dict[str, Any]:
        """内部计算函数"""
        original_hour = solar.getHour()

        if use_true_solar:
            solar = self._apply_true_solar_time(solar, longitude)

        lunar = solar.getLunar()

        year_ganzhi = str(lunar.getYearInGanZhi())
        month_ganzhi = str(lunar.getMonthInGanZhi())
        day_ganzhi = str(lunar.getDayInGanZhi())
        hour_ganzhi = str(lunar.getTimeInGanZhi())
        year_nayin = str(lunar.getYearNaYin())

        hour_zhi = hour_ganzhi[1]
        hour_zhi_cn = {
            "子": "子时",
            "丑": "丑时",
            "寅": "寅时",
            "卯": "卯时",
            "辰": "辰时",
            "巳": "巳时",
            "午": "午时",
            "未": "未时",
            "申": "申时",
            "酉": "酉时",
            "戌": "戌时",
            "亥": "亥时",
        }.get(hour_zhi, "时")

        bz = lunar.getEightChar()

        true_solar_time = f"{solar.getHour():02d}:{solar.getMinute():02d}"

        return {
            "year": year_ganzhi,
            "month": month_ganzhi,
            "day": day_ganzhi,
            "hour": hour_ganzhi,
            "year_nayin": str(lunar.getYearNaYin()),
            "month_nayin": str(lunar.getMonthNaYin()),
            "day_nayin": str(lunar.getDayNaYin()),
            "hour_nayin": str(lunar.getTimeNaYin()),
            "year_yinyang": self._get_yinyang(year_ganzhi[0]),
            "month_yinyang": self._get_yinyang(month_ganzhi[0]),
            "day_yinyang": self._get_yinyang(day_ganzhi[0]),
            "hour_yinyang": self._get_yinyang(hour_ganzhi[0]),
            "solar_term": lunar.getJieQi() or "无",
            "leap_month": False,
            "true_solar_time": true_solar_time,
            "lunar_date": str(lunar) + hour_zhi_cn,
            "solar_date": str(solar),
            "zodiac": lunar.getYearShengXiao(),
            "ten_gods": {
                "year_gan": "年主",
                "month_gan": self._get_ten_god(year_ganzhi[0], month_ganzhi[0]),
                "day_gan": self._get_ten_god(year_ganzhi[0], day_ganzhi[0]),
                "hour_gan": self._get_ten_god(year_ganzhi[0], hour_ganzhi[0]),
                "year_zhi": "年主",
                "month_zhi": self._get_ten_god(year_ganzhi[0], month_ganzhi[1]),
                "day_zhi": self._get_ten_god(year_ganzhi[0], day_ganzhi[1]),
                "hour_zhi": self._get_ten_god(year_ganzhi[0], hour_ganzhi[1]),
            },
            "nayin_changsheng": {
                "year": self._get_changsheng_info(year_ganzhi, year_ganzhi[1]),
                "month": self._get_changsheng_info(month_ganzhi, month_ganzhi[1]),
                "day": self._get_changsheng_info(day_ganzhi, day_ganzhi[1]),
                "hour": self._get_changsheng_info(hour_ganzhi, hour_ganzhi[1]),
            },
            "nian_gan_changsheng": {
                "month_zhi": self._get_changsheng_by_nayin(year_nayin, month_ganzhi[1]),
                "day_zhi": self._get_changsheng_by_nayin(year_nayin, day_ganzhi[1]),
                "hour_zhi": self._get_changsheng_by_nayin(year_nayin, hour_ganzhi[1]),
            },
            "taiyuan": self._calculate_taiyuan(
                month_ganzhi[0], month_ganzhi[1], year_nayin
            ),
            "minggong": self._calculate_minggong(
                year_ganzhi[0], month_ganzhi[1], hour_ganzhi[1], year_nayin, solar
            ),
            "shengong": self._calculate_shengong(
                year_ganzhi[0],
                day_ganzhi[0],
                month_ganzhi[1],
                hour_ganzhi[1],
                year_nayin,
                solar,
            ),
            "original_solar": {
                "year": solar.getYear(),
                "month": solar.getMonth(),
                "day": solar.getDay(),
                "hour": original_hour,
                "minute": solar.getMinute(),
            },
        }

    def _apply_true_solar_time(self, solar: Solar, longitude: float) -> Solar:
        """
        计算真太阳时
        真太阳时 = 平太阳时 + 真平太阳时差
        真平太阳时差 = 经度差 * 4分钟 (每度4分钟)
        """
        standard_longitude = 120.0  # 中国标准时区东经120度
        longitude_diff = longitude - standard_longitude
        time_diff_minutes = longitude_diff * 4

        new_hour = solar.getHour()
        new_minute = solar.getMinute() + int(time_diff_minutes)

        if new_minute >= 60:
            new_hour += new_minute // 60
            new_minute = new_minute % 60
        elif new_minute < 0:
            new_hour -= 1
            new_minute += 60

        if new_hour >= 24:
            new_hour -= 24
            solar = Solar.fromYmdHms(
                solar.getYear(),
                solar.getMonth(),
                solar.getDay() + 1,
                new_hour,
                new_minute,
                solar.getSecond(),
            )
        elif new_hour < 0:
            new_hour += 24
            solar = Solar.fromYmdHms(
                solar.getYear(),
                solar.getMonth(),
                solar.getDay() - 1,
                new_hour,
                new_minute,
                solar.getSecond(),
            )
        else:
            solar = Solar.fromYmdHms(
                solar.getYear(),
                solar.getMonth(),
                solar.getDay(),
                new_hour,
                new_minute,
                solar.getSecond(),
            )

        return solar

    def _handle_midnight_crossing(
        self, year: int, month: int, day: int, hour: int, minute: int
    ) -> Tuple[int, int, int, int, int]:
        """
        处理子时跨日
        子时(23:00-23:59)属于次日
        """
        if hour >= 23:
            dt = datetime.datetime(year, month, day, hour, minute) + datetime.timedelta(
                hours=1
            )
            return dt.year, dt.month, dt.day, dt.hour, dt.minute
        return year, month, day, hour, minute

    def _get_nayin(self, ganzhi: str) -> str:
        """获取纳音"""
        nayin_map = {
            "海中金": "甲子乙丑",
            "炉中火": "丙寅丁卯",
            "大林木": "戊辰己巳",
            "路旁土": "庚午辛未",
            "剑锋金": "壬申癸酉",
            "山头火": "甲戌乙亥",
            "涧下水": "丙子丁丑",
            "城头土": "戊寅己卯",
            "白蜡金": "庚辰辛巳",
            "杨柳木": "壬午癸未",
            "井泉水": "甲申乙酉",
            "屋上土": "丙戌丁亥",
            "霹雳火": "戊子己丑",
            "松柏木": "庚寅辛卯",
            "长流水": "壬辰癸巳",
            "砂石金": "甲午乙未",
            "山下火": "丙申丁酉",
            "平地木": "戊戌己亥",
            "壁上土": "庚子辛丑",
            "金箔金": "壬寅癸卯",
            "覆灯火": "甲辰乙巳",
            "天河水": "丙午丁未",
            "大驿土": "戊申己酉",
            "钗钏金": "庚戌辛亥",
            "桑柘木": "壬子癸丑",
            "大溪水": "甲寅乙卯",
            "砂石土": "丙辰丁巳",
            "天上火": "戊午己未",
            "石榴木": "庚申辛酉",
            "大海水": "壬戌癸亥",
        }
        for nayin, gz_str in nayin_map.items():
            for i in range(0, len(gz_str), 2):
                if gz_str[i : i + 2] == ganzhi:
                    return nayin
        return "未知"

    def _get_changsheng_info(self, ganzhi: str, zhi: str) -> dict:
        """获取纳音五行对应的十二长生信息"""
        nayin = self._get_nayin(ganzhi)
        wuxing = self.NAYIN_WUXING.get(nayin, "")
        changsheng_start = self.NAYIN_CHANGSHENG.get(wuxing, "")

        if not changsheng_start or not zhi:
            return {
                "nayin": nayin,
                "wuxing": wuxing,
                "position": "未知",
                "ji_xiong": "未知",
            }

        start_index = self.ZHI_INDEX.get(changsheng_start, 0)
        zhi_index = self.ZHI_INDEX.get(zhi, 0)

        position_index = (zhi_index - start_index) % 12
        position = self.CHANGSHENG_12[position_index]
        ji_xiong = self.JI_XIONG.get(position, "未知")

        return {
            "nayin": nayin,
            "wuxing": wuxing,
            "position": position,
            "ji_xiong": ji_xiong,
        }

    def _get_changsheng_by_gan(self, gan: str, zhi: str) -> dict:
        """根据天干纳音计算地支的十二长生（用于年干坐三支）"""
        nayin = self.GAN_NAYIN.get(gan, "")
        wuxing = self.NAYIN_WUXING.get(nayin, "")
        changsheng_start = self.NAYIN_CHANGSHENG.get(wuxing, "")

        if not changsheng_start or not zhi:
            return {
                "nayin": nayin,
                "wuxing": wuxing,
                "position": "未知",
                "ji_xiong": "未知",
            }

        start_index = self.ZHI_INDEX.get(changsheng_start, 0)
        zhi_index = self.ZHI_INDEX.get(zhi, 0)

        position_index = (zhi_index - start_index) % 12
        position = self.CHANGSHENG_12[position_index]
        ji_xiong = self.JI_XIONG.get(position, "未知")

        return {
            "nayin": nayin,
            "wuxing": wuxing,
            "position": position,
            "ji_xiong": ji_xiong,
        }

    def _get_changsheng_by_nayin(self, nayin: str, zhi: str) -> dict:
        """根据纳音计算地支的十二长生（用于年纳音坐三支）"""
        wuxing = self.NAYIN_WUXING.get(nayin, "")
        changsheng_start = self.NAYIN_CHANGSHENG.get(wuxing, "")

        if not changsheng_start or not zhi:
            return {
                "nayin": nayin,
                "wuxing": wuxing,
                "position": "未知",
                "ji_xiong": "未知",
            }

        start_index = self.ZHI_INDEX.get(changsheng_start, 0)
        zhi_index = self.ZHI_INDEX.get(zhi, 0)

        position_index = (zhi_index - start_index) % 12
        position = self.CHANGSHENG_12[position_index]
        ji_xiong = self.JI_XIONG.get(position, "未知")

        return {
            "nayin": nayin,
            "wuxing": wuxing,
            "position": position,
            "ji_xiong": ji_xiong,
        }

    def _get_yinyang(self, gan: str) -> str:
        """获取天干阴阳"""
        yinyang_map = {
            "甲": "阳",
            "乙": "阴",
            "丙": "阳",
            "丁": "阴",
            "戊": "阳",
            "己": "阴",
            "庚": "阳",
            "辛": "阴",
            "壬": "阳",
            "癸": "阴",
        }
        return yinyang_map.get(gan, "未知")

    def _get_ten_god(self, day_gan: str, other_gan: str) -> str:
        """获取十神"""
        ten_god_map = {
            ("甲", "甲"): "比肩",
            ("甲", "乙"): "劫财",
            ("甲", "丙"): "食神",
            ("甲", "丁"): "伤官",
            ("甲", "戊"): "偏财",
            ("甲", "己"): "正财",
            ("甲", "庚"): "七杀",
            ("甲", "辛"): "正官",
            ("甲", "壬"): "偏印",
            ("甲", "癸"): "正印",
            ("乙", "甲"): "劫财",
            ("乙", "乙"): "比肩",
            ("乙", "丙"): "伤官",
            ("乙", "丁"): "食神",
            ("乙", "戊"): "正财",
            ("乙", "己"): "偏财",
            ("乙", "庚"): "正官",
            ("乙", "辛"): "七杀",
            ("乙", "壬"): "正印",
            ("乙", "癸"): "偏印",
            ("丙", "甲"): "正印",
            ("丙", "乙"): "偏印",
            ("丙", "丙"): "比肩",
            ("丙", "丁"): "劫财",
            ("丙", "戊"): "食神",
            ("丙", "己"): "伤官",
            ("丙", "庚"): "偏财",
            ("丙", "辛"): "正财",
            ("丙", "壬"): "七杀",
            ("丙", "癸"): "正官",
            ("丁", "甲"): "偏印",
            ("丁", "乙"): "正印",
            ("丁", "丙"): "劫财",
            ("丁", "丁"): "比肩",
            ("丁", "戊"): "伤官",
            ("丁", "己"): "食神",
            ("丁", "庚"): "正财",
            ("丁", "辛"): "偏财",
            ("丁", "壬"): "正官",
            ("丁", "癸"): "七杀",
            ("戊", "甲"): "七杀",
            ("戊", "乙"): "正官",
            ("戊", "丙"): "偏印",
            ("戊", "丁"): "正印",
            ("戊", "戊"): "比肩",
            ("戊", "己"): "劫财",
            ("戊", "庚"): "食神",
            ("戊", "辛"): "伤官",
            ("戊", "壬"): "偏财",
            ("戊", "癸"): "正财",
            ("己", "甲"): "正官",
            ("己", "乙"): "七杀",
            ("己", "丙"): "正印",
            ("己", "丁"): "偏印",
            ("己", "戊"): "劫财",
            ("己", "己"): "比肩",
            ("己", "庚"): "伤官",
            ("己", "辛"): "食神",
            ("己", "壬"): "正财",
            ("己", "癸"): "偏财",
            ("庚", "甲"): "偏财",
            ("庚", "乙"): "正财",
            ("庚", "丙"): "七杀",
            ("庚", "丁"): "正官",
            ("庚", "戊"): "偏印",
            ("庚", "己"): "正印",
            ("庚", "庚"): "比肩",
            ("庚", "辛"): "劫财",
            ("庚", "壬"): "食神",
            ("庚", "癸"): "伤官",
            ("辛", "甲"): "正财",
            ("辛", "乙"): "偏财",
            ("辛", "丙"): "正官",
            ("辛", "丁"): "七杀",
            ("辛", "戊"): "正印",
            ("辛", "己"): "偏印",
            ("辛", "庚"): "劫财",
            ("辛", "辛"): "比肩",
            ("辛", "壬"): "伤官",
            ("辛", "癸"): "食神",
            ("壬", "甲"): "食神",
            ("壬", "乙"): "伤官",
            ("壬", "丙"): "偏财",
            ("壬", "丁"): "正财",
            ("壬", "戊"): "七杀",
            ("壬", "己"): "正官",
            ("壬", "庚"): "偏印",
            ("壬", "辛"): "正印",
            ("壬", "壬"): "比肩",
            ("壬", "癸"): "劫财",
            ("癸", "甲"): "伤官",
            ("癸", "乙"): "食神",
            ("癸", "丙"): "正财",
            ("癸", "丁"): "偏财",
            ("癸", "戊"): "正官",
            ("癸", "己"): "七杀",
            ("癸", "庚"): "正印",
            ("癸", "辛"): "偏印",
            ("癸", "壬"): "劫财",
            ("癸", "癸"): "比肩",
        }
        return ten_god_map.get((day_gan, other_gan), "未知")

    def _calculate_taiyuan(
        self, month_gan: str, month_zhi: str, year_nayin: str
    ) -> Dict[str, Any]:
        """
        计算胎元
        口诀：月干进一，月支进三
        """
        gan_index = self.GAN_LIST.index(month_gan) if month_gan in self.GAN_LIST else 0
        new_gan = self.GAN_LIST[(gan_index + 1) % 10]

        zhi_index = self.ZHI_LIST.index(month_zhi) if month_zhi in self.ZHI_LIST else 0
        new_zhi = self.ZHI_LIST[(zhi_index + 3) % 12]

        ganzhi = new_gan + new_zhi
        nayin = self._get_nayin(ganzhi)
        wuxing = self.NAYIN_WUXING.get(nayin, "")
        changsheng = self._get_changsheng_by_nayin(nayin, new_zhi)
        nian_nayin_changsheng = self._get_changsheng_by_nayin(year_nayin, new_zhi)

        return {
            "gan": new_gan,
            "zhi": new_zhi,
            "ganzhi": ganzhi,
            "nayin": nayin,
            "wuxing": wuxing,
            "changsheng": changsheng,
            "nian_nayin_changsheng": nian_nayin_changsheng,
        }

    def _calculate_minggong(
        self,
        year_gan: str,
        month_zhi: str,
        hour_zhi: str,
        year_nayin: str,
        solar: Optional[Solar] = None,
    ) -> Dict[str, Any]:
        """
        计算命宫（果老星宗算法）
        口诀：时加太阳，顺数至卯

        参数:
            year_gan: 年干
            month_zhi: 月支
            hour_zhi: 时支
            year_nayin: 年纳音
            solar: Solar对象，用于计算太阳位置
        """
        if solar:
            # 使用果老星宗算法
            year = solar.getYear()
            month = solar.getMonth()
            day = solar.getDay()
            hour = solar.getHour()
            minute = solar.getMinute()

            # 获取太阳宫位
            sun_zhi, sun_degree = get_sun_position(year, month, day, hour, minute)

            # 计算命宫地支
            minggong_zhi = calculate_minggong_guolao(hour_zhi, sun_zhi, sun_degree)
        else:
            # 降级为旧算法
            month_num = self.ZHI_INDEX.get(month_zhi, 0) + 1
            hour_num = self.HOUR_ZHI_NUM.get(hour_zhi, 1)
            minggong_zhi_index = (10 - month_num - hour_num) % 12
            minggong_zhi = self.ZHI_LIST[minggong_zhi_index]

        # 计算命宫天干（果老星宗算法）
        # 命宫天干: 从年干起，按命宫地支的位置顺数
        # 在六十甲子表中:
        #   - position p 的 gan = p % 10, zhi = p % 12
        #   - 年干(索引g)出现在 position g, g+10, g+20, g+30, g+40, g+50
        # 从年干的位置开始数，每数1步，position+1，gan和zhi都按60甲子规律变化
        # 找到数到命宫地支时的gan
        minggong_zhi_index = self.ZHI_INDEX.get(minggong_zhi, 0)
        year_gan_index = self.GAN_LIST.index(year_gan)

        # 在60甲子中，年干(given by year_gan_index)首次出现在位置 year_gan_index
        # 从该位置开始数，找到第一个zhi等于minggong_zhi_index的位置
        minggong_gan_index = year_gan_index  # default fallback

        for start in range(year_gan_index, 60, 10):
            # 从这个start位置开始数
            # position start 的 gan = start % 10, zhi = start % 12
            # 如果 start % 12 == minggong_zhi_index，则start就是答案
            # 否则，从 start+1 开始数，gan和zhi按照 position 的规则变化
            # 即 position p 的 gan = p % 10, zhi = p % 12
            for d in range(60):
                pos = (start + d) % 60
                if pos % 12 == minggong_zhi_index:
                    # 找到了！位置pos的gan是pos%10
                    minggong_gan_index = pos % 10
                    break
            else:
                continue
            break
        minggong_gan = self.GAN_LIST[minggong_gan_index]

        ganzhi = minggong_gan + minggong_zhi
        nayin = self._get_nayin(ganzhi)
        wuxing = self.NAYIN_WUXING.get(nayin, "")
        changsheng = self._get_changsheng_by_nayin(nayin, minggong_zhi)
        nian_nayin_changsheng = self._get_changsheng_by_nayin(year_nayin, minggong_zhi)

        return {
            "gan": minggong_gan,
            "zhi": minggong_zhi,
            "ganzhi": ganzhi,
            "nayin": nayin,
            "wuxing": wuxing,
            "changsheng": changsheng,
            "nian_nayin_changsheng": nian_nayin_changsheng,
        }

    def _calculate_shengong(
        self,
        year_gan: str,
        day_gan: str,
        month_zhi: str,
        hour_zhi: str,
        year_nayin: str,
        solar: Optional[Solar] = None,
    ) -> Dict[str, Any]:
        """
        计算身宫（果老星宗算法）
        口诀：时加太阴，逆数至酉

        参数:
            year_gan: 年干
            day_gan: 日干
            month_zhi: 月支
            hour_zhi: 时支
            year_nayin: 年纳音
            solar: Solar对象，用于计算太阴位置
        """
        if solar:
            # 使用果老星宗算法
            year = solar.getYear()
            month = solar.getMonth()
            day = solar.getDay()
            hour = solar.getHour()
            minute = solar.getMinute()

            # 获取太阴宫位
            moon_zhi, moon_degree = get_moon_position(year, month, day, hour, minute)

            # 计算身宫地支
            shengong_zhi = calculate_shengong_guolao(hour_zhi, moon_zhi, moon_degree)
        else:
            # 降级为旧算法
            month_num = self.ZHI_INDEX.get(month_zhi, 0) + 1
            hour_num = self.HOUR_ZHI_NUM.get(hour_zhi, 1)
            shengong_zhi_index = (month_num + hour_num) % 12
            shengong_zhi = self.ZHI_LIST[shengong_zhi_index]

        # 计算身宫天干（果老星宗算法）
        # 身宫天干: 从日干起，按身宫地支的位置顺数
        # 在六十甲子表中:
        #   - position p 的 gan = p % 10, zhi = p % 12
        #   - 日干(索引g)出现在 position g, g+10, g+20, g+30, g+40, g+50
        # 从日干的位置开始数，找到第一个zhi等于shengong_zhi_index的位置
        shengong_zhi_index = self.ZHI_INDEX.get(shengong_zhi, 0)
        day_gan_index = self.GAN_LIST.index(day_gan)

        shengong_gan_index = day_gan_index  # default fallback

        for start in range(day_gan_index, 60, 10):
            for d in range(60):
                pos = (start + d) % 60
                if pos % 12 == shengong_zhi_index:
                    shengong_gan_index = pos % 10
                    break
            else:
                continue
            break
        shengong_gan = self.GAN_LIST[shengong_gan_index]

        ganzhi = shengong_gan + shengong_zhi
        nayin = self._get_nayin(ganzhi)
        wuxing = self.NAYIN_WUXING.get(nayin, "")
        changsheng = self._get_changsheng_by_nayin(nayin, shengong_zhi)
        nian_nayin_changsheng = self._get_changsheng_by_nayin(year_nayin, shengong_zhi)

        return {
            "gan": shengong_gan,
            "zhi": shengong_zhi,
            "ganzhi": ganzhi,
            "nayin": nayin,
            "wuxing": wuxing,
            "changsheng": changsheng,
            "nian_nayin_changsheng": nian_nayin_changsheng,
        }

        return {
            "gan": shengong_gan,
            "zhi": shengong_zhi,
            "ganzhi": ganzhi,
            "nayin": nayin,
            "wuxing": wuxing,
            "changsheng": changsheng,
        }


def calculate_bazi(
    year: int,
    month: int,
    day: int,
    hour: int = 12,
    minute: int = 0,
    is_lunar: bool = False,
    is_ganzhi: bool = False,
    ganzhi_input: str = "",
    is_leap_month: bool = False,
    longitude: float = 120.0,
    use_true_solar: bool = True,
) -> dict:
    """
    便捷函数：计算八字

    用法示例：
    1. 公历输入：calculate_bazi(1990, 5, 15, 15, 30)
    2. 农历输入：calculate_bazi(1990, 4, 20, is_lunar=True)
    3. 干支输入：calculate_bazi(0, 0, 0, is_ganzhi=True, ganzhi_input="甲子/丙寅/戊辰/壬申")
    4. 农历闰月：calculate_bazi(1990, 5, 15, is_lunar=True, is_leap_month=True)
    5. 关闭真太阳时：calculate_bazi(1990, 5, 15, 15, 30, use_true_solar=False)
    6. 指定经度：calculate_bazi(1990, 5, 15, 15, 30, longitude=121.47)
    """
    calc = BaziCalculator()

    if is_ganzhi:
        parts = ganzhi_input.replace(" ", "").split("/")
        if len(parts) != 4:
            raise ValueError("干支输入格式错误，应为：年柱/月柱/日柱/时柱")
        return calc.calculate_from_ganzhi(parts[0], parts[1], parts[2], parts[3])

    year, month, day, hour, minute = calc._handle_midnight_crossing(
        year, month, day, hour, minute
    )

    if is_lunar:
        return calc.calculate_from_lunar(
            year, month, day, hour, minute, is_leap_month, longitude, use_true_solar
        )
    else:
        return calc.calculate_from_solar(
            year, month, day, hour, minute, longitude, use_true_solar
        )


def print_bazi(result: dict):
    """格式化打印八字结果"""
    print(f"农历: {result['lunar_date']}")
    print(f"四柱: {result['year']} {result['month']} {result['day']} {result['hour']}")
    print(f"生肖: {result['zodiac']}")
    print(f"节气: {result['solar_term']}")
    print(
        f"纳音: {result['year_nayin']} {result['month_nayin']} {result['day_nayin']} {result['hour_nayin']}"
    )
    print(
        f"阴阳: {result['year_yinyang']} {result['month_yinyang']} {result['day_yinyang']} {result['hour_yinyang']}"
    )

    if "nayin_changsheng" in result:
        cs = result["nayin_changsheng"]
        print("【四柱天干自坐纳音十二长生】")
        print(
            f"  年柱 {result['year']}: {cs['year']['nayin']}({cs['year']['wuxing']}) - {cs['year']['position']} [{cs['year']['ji_xiong']}]"
        )
        print(
            f"  月柱 {result['month']}: {cs['month']['nayin']}({cs['month']['wuxing']}) - {cs['month']['position']} [{cs['month']['ji_xiong']}]"
        )
        print(
            f"  日柱 {result['day']}: {cs['day']['nayin']}({cs['day']['wuxing']}) - {cs['day']['position']} [{cs['day']['ji_xiong']}]"
        )
        print(
            f"  时柱 {result['hour']}: {cs['hour']['nayin']}({cs['hour']['wuxing']}) - {cs['hour']['position']} [{cs['hour']['ji_xiong']}]"
        )

        ji_list = []
        ping_list = []
        xiong_list = []
        for key in ["year", "month", "day", "hour"]:
            ji_x = cs[key]["ji_xiong"]
            pos = cs[key]["position"]
            if ji_x == "吉":
                ji_list.append(f"{result[key][:1]}{pos}")
            elif ji_x == "平":
                ping_list.append(f"{result[key][:1]}{pos}")
            elif ji_x == "凶":
                xiong_list.append(f"{result[key][:1]}{pos}")

        if ji_list or ping_list or xiong_list:
            print("【吉凶总论】")
            if ji_list:
                print(f"  四贵(吉): {', '.join(ji_list)}")
            if ping_list:
                print(f"  四平(平): {', '.join(ping_list)}")
            if xiong_list:
                print(f"  四凶(凶): {', '.join(xiong_list)}")

    if "nian_gan_changsheng" in result:
        ngcs = result["nian_gan_changsheng"]
        year_gan_nayin = result.get("year_nayin", "")
        print("【年干坐月日时三支纳音十二长生】")
        print(f"  年干{result['year'][0]}纳音{year_gan_nayin}")
        print(
            f"  月支{result['month'][1]}: {ngcs['month_zhi']['nayin']}({ngcs['month_zhi']['wuxing']}) - {ngcs['month_zhi']['position']} [{ngcs['month_zhi']['ji_xiong']}]"
        )
        print(
            f"  日支{result['day'][1]}: {ngcs['day_zhi']['nayin']}({ngcs['day_zhi']['wuxing']}) - {ngcs['day_zhi']['position']} [{ngcs['day_zhi']['ji_xiong']}]"
        )
        print(
            f"  时支{result['hour'][1]}: {ngcs['hour_zhi']['nayin']}({ngcs['hour_zhi']['wuxing']}) - {ngcs['hour_zhi']['position']} [{ngcs['hour_zhi']['ji_xiong']}]"
        )

        ji_list = []
        ping_list = []
        xiong_list = []
        for key in ["month_zhi", "day_zhi", "hour_zhi"]:
            ji_x = ngcs[key]["ji_xiong"]
            pos = ngcs[key]["position"]
            if ji_x == "吉":
                if key == "month_zhi":
                    ji_list.append(f"月{pos}")
                elif key == "day_zhi":
                    ji_list.append(f"日{pos}")
                elif key == "hour_zhi":
                    ji_list.append(f"时{pos}")
            elif ji_x == "平":
                if key == "month_zhi":
                    ping_list.append(f"月{pos}")
                elif key == "day_zhi":
                    ping_list.append(f"日{pos}")
                elif key == "hour_zhi":
                    ping_list.append(f"时{pos}")
            elif ji_x == "凶":
                if key == "month_zhi":
                    xiong_list.append(f"月{pos}")
                elif key == "day_zhi":
                    xiong_list.append(f"日{pos}")
                elif key == "hour_zhi":
                    xiong_list.append(f"时{pos}")

        if ji_list or ping_list or xiong_list:
            print("【年干坐支吉凶总论】")
            if ji_list:
                print(f"  四贵(吉): {', '.join(ji_list)}")
            if ping_list:
                print(f"  四平(平): {', '.join(ping_list)}")
            if xiong_list:
                print(f"  四凶(凶): {', '.join(xiong_list)}")

    if "taiyuan" in result:
        ty = result["taiyuan"]
        print("【胎元】（先天受孕之宫）")
        print(
            f"  {ty['ganzhi']} - {ty['nayin']}({ty['wuxing']}) - {ty['changsheng']['position']} [{ty['changsheng']['ji_xiong']}]"
        )
        print(
            f"  年纳音坐: {ty['nian_nayin_changsheng']['position']} [{ty['nian_nayin_changsheng']['ji_xiong']}]"
        )

    if "minggong" in result:
        mg = result["minggong"]
        print("【命宫】（命之归宿）")
        print(
            f"  {mg['ganzhi']} - {mg['nayin']}({mg['wuxing']}) - {mg['changsheng']['position']} [{mg['changsheng']['ji_xiong']}]"
        )
        print(
            f"  年纳音坐: {mg['nian_nayin_changsheng']['position']} [{mg['nian_nayin_changsheng']['ji_xiong']}]"
        )

    if "shengong" in result:
        sg = result["shengong"]
        print("【身宫】（后天身心）")
        print(
            f"  {sg['ganzhi']} - {sg['nayin']}({sg['wuxing']}) - {sg['changsheng']['position']} [{sg['changsheng']['ji_xiong']}]"
        )
        print(
            f"  年纳音坐: {sg['nian_nayin_changsheng']['position']} [{sg['nian_nayin_changsheng']['ji_xiong']}]"
        )


if __name__ == "__main__":
    print("=" * 50)
    print("=== 1990年5月15日15:30 测试 ===")
    print("=" * 50)
    result = calculate_bazi(1990, 5, 15, 15, 30)
    print_bazi(result)

    print("\n" + "=" * 50)
    print("=== 2006年1月1日12:30 测试 ===")
    print("=" * 50)
    result = calculate_bazi(2006, 1, 1, 12, 30)
    print_bazi(result)
