# -*- coding: utf-8 -*-
"""
流年算法模块
使用 lunar-python 万年历库
获取当前设备时间，计算流年、流月、流日
支持查询任意时间的流年信息
"""

import datetime
from typing import Dict, Any, List, Optional
from lunar_python import Lunar, Solar

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from 八字排盘算法 import BaziCalculator


class LiuNianCalculator:
    """流年计算器"""

    def __init__(self):
        self.bazi_calc = BaziCalculator()
        self.GAN_LIST = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
        self.ZHI_LIST = [
            "子",
            "丑",
            "寅",
            "卯",
            "辰",
            "巳",
            "午",
            "未",
            "申",
            "酉",
            "戌",
            "亥",
        ]

    def get_current_liunian(self) -> Dict[str, Any]:
        """获取当前流年流月流日"""
        now = datetime.datetime.now()
        return self.get_liunian(now.year, now.month, now.day)

    def get_liunian(self, year: int, month: int = 1, day: int = 1) -> Dict[str, Any]:
        """
        获取指定时间的流年流月流日

        参数:
            year: 年份
            month: 月份 (1-12)
            day: 日期 (1-31)
        """
        solar = Solar.fromYmd(year, month, day)
        lunar = solar.getLunar()

        year_ganzhi = str(lunar.getYearInGanZhi())
        month_ganzhi = str(lunar.getMonthInGanZhi())
        day_ganzhi = str(lunar.getDayInGanZhi())

        year_nayin = str(lunar.getYearNaYin())
        month_nayin = str(lunar.getMonthNaYin())
        day_nayin = str(lunar.getDayNaYin())

        year_wuxing = self.bazi_calc.NAYIN_WUXING.get(year_nayin, "")
        month_wuxing = self.bazi_calc.NAYIN_WUXING.get(month_nayin, "")
        day_wuxing = self.bazi_calc.NAYIN_WUXING.get(day_nayin, "")

        year_changsheng = self._get_changsheng_info(year_ganzhi, year_ganzhi[1])

        result = {
            "流年": {
                "ganzhi": year_ganzhi,
                "nayin": year_nayin,
                "wuxing": year_wuxing,
                "position": year_changsheng.get("position", "未知"),
                "ji_xiong": year_changsheng.get("ji_xiong", "未知"),
            },
            "流月": {
                "ganzhi": month_ganzhi,
                "nayin": month_nayin,
                "wuxing": month_wuxing,
            },
            "流日": {"ganzhi": day_ganzhi, "nayin": day_nayin, "wuxing": day_wuxing},
            "当前时间": f"{year}-{month:02d}-{day:02d}",
            "农历": str(lunar),
        }

        return result

    def get_year_months(self, year: int) -> Dict[str, Any]:
        """
        获取某年12个月的干支列表

        参数:
            year: 年份
        """
        months_data = []

        for month in range(1, 13):
            try:
                solar = Solar.fromYmd(year, month, 1)
                lunar = solar.getLunar()
                month_ganzhi = str(lunar.getMonthInGanZhi())
                month_nayin = str(lunar.getMonthNaYin())
                month_wuxing = self.bazi_calc.NAYIN_WUXING.get(month_nayin, "")

                months_data.append(
                    {
                        "month": month,
                        "ganzhi": month_ganzhi,
                        "nayin": month_nayin,
                        "wuxing": month_wuxing,
                    }
                )
            except Exception as e:
                months_data.append(
                    {
                        "month": month,
                        "ganzhi": "未知",
                        "nayin": "未知",
                        "wuxing": "未知",
                        "error": str(e),
                    }
                )

        return {"year": year, "months": months_data}

    def get_month_days(self, year: int, month: int) -> Dict[str, Any]:
        """
        获取某年某月所有日期的干支列表

        参数:
            year: 年份
            month: 月份 (1-12)
        """
        days_data = []

        max_day = self._get_days_in_month(year, month)

        for day in range(1, max_day + 1):
            try:
                solar = Solar.fromYmd(year, month, day)
                lunar = solar.getLunar()
                day_ganzhi = str(lunar.getDayInGanZhi())
                day_nayin = str(lunar.getDayNaYin())
                day_wuxing = self.bazi_calc.NAYIN_WUXING.get(day_nayin, "")

                days_data.append(
                    {
                        "day": day,
                        "ganzhi": day_ganzhi,
                        "nayin": day_nayin,
                        "wuxing": day_wuxing,
                        "lunar": str(lunar.getDay()),
                    }
                )
            except Exception as e:
                days_data.append(
                    {
                        "day": day,
                        "ganzhi": "未知",
                        "nayin": "未知",
                        "wuxing": "未知",
                        "error": str(e),
                    }
                )

        return {"year": year, "month": month, "days": days_data}

    def _get_days_in_month(self, year: int, month: int) -> int:
        """获取某年某月的天数"""
        if month == 2:
            return (
                29 if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0) else 28
            )
        if month in [4, 6, 9, 11]:
            return 30
        return 31

    def _get_changsheng_info(self, ganzhi: str, zhi: str) -> Dict[str, Any]:
        """获取十二长生信息（复用八字算法）"""
        return self.bazi_calc._get_changsheng_info(ganzhi, zhi)

    def get_years_liunian(
        self, start_year: int, count: int = 10
    ) -> List[Dict[str, Any]]:
        """
        获取多年流年数据

        参数:
            start_year: 起始年份
            count: 数量（默认10年）
        """
        years_data = []

        for i in range(count):
            year = start_year + i
            try:
                solar = Solar.fromYmd(year, 1, 1)
                lunar = solar.getLunar()

                year_ganzhi = str(lunar.getYearInGanZhi())
                year_nayin = str(lunar.getYearNaYin())
                year_wuxing = self.bazi_calc.NAYIN_WUXING.get(year_nayin, "")
                year_changsheng = (
                    self._get_changsheng_info(year_ganzhi, year_ganzhi[1])
                    if year_ganzhi
                    else {}
                )

                years_data.append(
                    {
                        "year": year,
                        "ganzhi": year_ganzhi,
                        "nayin": year_nayin,
                        "wuxing": year_wuxing,
                        "position": year_changsheng.get("position", "未知"),
                        "ji_xiong": year_changsheng.get("ji_xiong", "未知"),
                    }
                )
            except Exception as e:
                years_data.append(
                    {
                        "year": year,
                        "ganzhi": "未知",
                        "nayin": "未知",
                        "wuxing": "未知",
                        "position": "未知",
                        "ji_xiong": "未知",
                        "error": str(e),
                    }
                )

        return years_data


def get_current_liunian() -> Dict[str, Any]:
    """便捷函数：获取当前流年流月流日"""
    calc = LiuNianCalculator()
    return calc.get_current_liunian()


def get_liunian(year: int, month: int = 1, day: int = 1) -> Dict[str, Any]:
    """便捷函数：获取指定时间的流年流月流日"""
    calc = LiuNianCalculator()
    return calc.get_liunian(year, month, day)


def get_year_months(year: int) -> Dict[str, Any]:
    """便捷函数：获取某年12个月的干支列表"""
    calc = LiuNianCalculator()
    return calc.get_year_months(year)


def get_month_days(year: int, month: int) -> Dict[str, Any]:
    """便捷函数：获取某年某月所有日期的干支列表"""
    calc = LiuNianCalculator()
    return calc.get_month_days(year, month)


def get_years_liunian(start_year: int, count: int = 10) -> List[Dict[str, Any]]:
    """便捷函数：获取多年流年数据"""
    calc = LiuNianCalculator()
    return calc.get_years_liunian(start_year, count)


if __name__ == "__main__":
    print("=" * 50)
    print("=== 测试：获取当前流年流月流日 ===")
    print("=" * 50)
    result = get_current_liunian()
    print(f"当前时间: {result['当前时间']}")
    print(f"农历: {result['农历']}")
    print(
        f"流年: {result['流年']['ganzhi']} - {result['流年']['nayin']}({result['流年']['wuxing']}) - {result['流年']['position']} [{result['流年']['ji_xiong']}]"
    )
    print(
        f"流月: {result['流月']['ganzhi']} - {result['流月']['nayin']}({result['流月']['wuxing']})"
    )
    print(
        f"流日: {result['流日']['ganzhi']} - {result['流日']['nayin']}({result['流日']['wuxing']})"
    )

    print("\n" + "=" * 50)
    print("=== 测试：查询2025年的12个月 ===")
    print("=" * 50)
    year_result = get_year_months(2025)
    print(f"年份: {year_result['year']}")
    for m in year_result["months"]:
        print(f"  {m['month']:2d}月: {m['ganzhi']} - {m['nayin']}")

    print("\n" + "=" * 50)
    print("=== 测试：查询2025年3月的日期 ===")
    print("=" * 50)
    month_result = get_month_days(2025, 3)
    print(f"年份: {month_result['year']}, 月份: {month_result['month']}")
    for d in month_result["days"][:10]:
        print(f"  {d['day']:2d}日: {d['ganzhi']} - {d['nayin']}")
    print(f"  ... 共 {len(month_result['days'])} 天")
