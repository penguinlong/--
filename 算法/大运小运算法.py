# -*- coding: utf-8 -*-
"""
大运小运算法模块
基于禄命法古法排大运、小运
输入：八字排盘算法的输出结果
"""

import datetime
from typing import Dict, Any, List, Optional
from lunar_python import Lunar, Solar, JieQi

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from 八字排盘算法 import BaziCalculator


class DayunXiaoyunCalculator:
    """大运小运计算器（禄命法古法）"""

    GAN_LIST = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
    ZHI_LIST = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]

    def __init__(self):
        self.bazi_calc = BaziCalculator()

    def calculate(
        self, bazi_result: Dict[str, Any], gender: str, birth_solar: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        计算大运小运

        参数:
            bazi_result: 八字排盘算法的输出结果
            gender: 性别 ("male" 或 "female")
            birth_solar: 出生公历日期 {"year": int, "month": int, "day": int, "hour": int, "minute": int}

        返回:
            包含大运和小运信息的字典
        """
        year_ganzhi = bazi_result.get("year", "")
        month_ganzhi = bazi_result.get("month", "")
        year_gan = year_ganzhi[0] if year_ganzhi else ""

        is_yang_gan = self._is_yang_gan(year_gan)
        is_nan = gender == "male"

        direction = self._get_dayun_direction(is_yang_gan, is_nan)
        start_age_info = self._calculate_start_age(birth_solar, direction)
        start_age_years = start_age_info.get("years", 1)

        tongxian_list = self._calculate_tongxian(year_ganzhi, start_age_years)
        dayun_list = self._calculate_dayun(
            month_ganzhi,
            direction,
            start_age_years,
            birth_solar,
            start_age_info,
            year_gan,
        )

        xiaoyun_list = self._calculate_xiaoyun(is_nan, year_gan)

        return {
            "direction": direction,
            "start_age": start_age_info,
            "tongxian": tongxian_list,
            "dayun": dayun_list,
            "xiaoyun": xiaoyun_list,
        }

    def _is_yang_gan(self, gan: str) -> bool:
        """判断天干阴阳"""
        yang_gan = {"甲", "丙", "戊", "庚", "壬"}
        return gan in yang_gan

    def _get_dayun_direction(self, is_yang_gan: bool, is_nan: bool) -> str:
        """
        确定大运顺逆
        阳男阴女：顺行
        阴男阳女：逆行
        """
        if (is_yang_gan and is_nan) or (not is_yang_gan and not is_nan):
            return "顺行"
        else:
            return "逆行"

    def _calculate_start_age(
        self, birth_solar: Dict[str, Any], direction: str
    ) -> Dict[str, Any]:
        """
        计算起运岁数
        折除三日为一岁
        阳男阴女：从生日顺数到下一个节
        阴男阳女：从生日逆数到上一个节
        """
        birth_date = datetime.datetime(
            birth_solar.get("year", 2000),
            birth_solar.get("month", 1),
            birth_solar.get("day", 1),
            birth_solar.get("hour", 12),
            birth_solar.get("minute", 0),
        )

        solar = Solar.fromYmdHms(
            birth_solar.get("year", 2000),
            birth_solar.get("month", 1),
            birth_solar.get("day", 1),
            birth_solar.get("hour", 12),
            birth_solar.get("minute", 0),
            0,
        )

        jieqi_list = self._get_jieqi_list(solar.getYear())

        target_jieqi = None
        if direction == "顺行":
            for jq in jieqi_list:
                if jq > birth_date:
                    target_jieqi = jq
                    break
        else:
            for jq in reversed(jieqi_list):
                if jq < birth_date:
                    target_jieqi = jq
                    break

        if target_jieqi is None:
            return {"years": 1, "months": 0, "days": 0, "total_days": 3}

        if direction == "顺行":
            diff = target_jieqi - birth_date
        else:
            diff = birth_date - target_jieqi

        total_days = diff.days
        years = total_days // 3
        remaining_days = total_days % 3
        months = remaining_days * 4
        days = 0

        if months >= 12:
            years += months // 12
            months = months % 12

        return {
            "years": max(years, 1),
            "months": months,
            "days": days,
            "total_days": total_days,
            "target_jieqi": target_jieqi.strftime("%Y-%m-%d") if target_jieqi else None,
        }

    def _get_jieqi_list(self, year: int) -> List[datetime.datetime]:
        """获取一年的二十四节气日期列表（按时间顺序）"""
        jieqi_dates = []
        jieqi_names = [
            "立春",
            "惊蛰",
            "清明",
            "立夏",
            "芒种",
            "小暑",
            "立秋",
            "白露",
            "寒露",
            "立冬",
            "大雪",
            "小寒",
        ]

        try:
            for month in range(1, 13):
                for day in [4, 6, 8, 10, 12]:
                    try:
                        solar = Solar.fromYmd(year, month, day)
                        lunar = solar.getLunar()
                        jq = lunar.getPrevJieQi()
                        if jq and jq.getName() in jieqi_names:
                            jq_date = jq.getSolar()
                            jq_datetime = datetime.datetime(
                                jq_date.getYear(),
                                jq_date.getMonth(),
                                jq_date.getDay(),
                                jq_date.getHour(),
                                jq_date.getMinute(),
                            )
                            if jq_datetime not in jieqi_dates:
                                jieqi_dates.append(jq_datetime)
                    except:
                        pass
        except:
            pass

        jieqi_dates.sort()
        return jieqi_dates

    def _calculate_dayun(
        self,
        month_ganzhi: str,
        direction: str,
        start_age: int,
        birth_solar: Dict[str, Any],
        start_age_info: Dict[str, Any],
        year_gan: str,
    ) -> List[Dict[str, Any]]:
        """
        排大运干支
        从月柱下一位开始顺排或逆排
        每步大运管十年，从start_age+1岁开始
        """
        if not month_ganzhi or len(month_ganzhi) != 2:
            return []

        month_gan = month_ganzhi[0]
        month_zhi = month_ganzhi[1]

        gan_index = self.GAN_LIST.index(month_gan) if month_gan in self.GAN_LIST else 0
        zhi_index = self.ZHI_LIST.index(month_zhi) if month_zhi in self.ZHI_LIST else 0

        dayun_count = 20
        dayun_list = []
        current_age = start_age + 1

        birth_year = birth_solar.get("year", 2000)
        birth_month = birth_solar.get("month", 1)
        birth_day = birth_solar.get("day", 1)

        target_jieqi_date = start_age_info.get("target_jieqi")
        if target_jieqi_date:
            try:
                jieqi_parts = target_jieqi_date.split("-")
                jieqi_year = int(jieqi_parts[0])
                jieqi_month = int(jieqi_parts[1])
                jieqi_day = int(jieqi_parts[2].split(" ")[0])
            except:
                jieqi_year = birth_year + start_age
                jieqi_month = birth_month
                jieqi_day = birth_day
        else:
            jieqi_year = birth_year + start_age
            jieqi_month = birth_month
            jieqi_day = birth_day

        for i in range(dayun_count):
            if direction == "顺行":
                next_gan_index = (gan_index + i + 1) % 10
                next_zhi_index = (zhi_index + i + 1) % 12
            else:
                next_gan_index = (gan_index - i - 1) % 10
                next_zhi_index = (zhi_index - i - 1) % 12

            ganzhi = self.GAN_LIST[next_gan_index] + self.ZHI_LIST[next_zhi_index]
            dayun_gan = self.GAN_LIST[next_gan_index]
            nayin = self._get_nayin(ganzhi)
            wuxing = self.bazi_calc.NAYIN_WUXING.get(nayin, "")
            changsheng = self.bazi_calc._get_changsheng_info(
                ganzhi, self.ZHI_LIST[next_zhi_index]
            )
            ten_god = self.bazi_calc._get_ten_god(year_gan, dayun_gan)

            start_year = jieqi_year + i * 10
            start_month = jieqi_month
            start_day = jieqi_day

            dayun_list.append(
                {
                    "index": i + 1,
                    "ganzhi": ganzhi,
                    "nayin": nayin,
                    "wuxing": wuxing,
                    "position": changsheng.get("position", ""),
                    "ji_xiong": changsheng.get("ji_xiong", ""),
                    "ten_god": ten_god,
                    "start_age": current_age,
                    "end_age": current_age + 9,
                    "start_year": start_year,
                    "start_date": f"{start_year}.{start_month}.{start_day}",
                }
            )

            current_age += 10

        return dayun_list

    def _calculate_tongxian(
        self, year_ganzhi: str, start_age: int
    ) -> List[Dict[str, Any]]:
        """
        排童限干支
        从年柱开始顺行
        1岁到start_age岁为童限（包含起运年）
        """
        if not year_ganzhi or len(year_ganzhi) != 2:
            return []

        year_gan = year_ganzhi[0]
        year_zhi = year_ganzhi[1]

        gan_index = self.GAN_LIST.index(year_gan) if year_gan in self.GAN_LIST else 0
        zhi_index = self.ZHI_LIST.index(year_zhi) if year_zhi in self.ZHI_LIST else 0

        tongxian_list = []
        for age in range(1, start_age + 1):
            g_idx = (gan_index + age - 1) % 10
            z_idx = (zhi_index + age - 1) % 12

            ganzhi = self.GAN_LIST[g_idx] + self.ZHI_LIST[z_idx]
            nayin = self._get_nayin(ganzhi)
            wuxing = self.bazi_calc.NAYIN_WUXING.get(nayin, "")

            tongxian_list.append(
                {"age": age, "ganzhi": ganzhi, "nayin": nayin, "wuxing": wuxing}
            )

        return tongxian_list

    def _calculate_xiaoyun(
        self, is_nan: bool, year_gan: str = ""
    ) -> List[Dict[str, Any]]:
        """
        排小运
        男命：1岁起丙寅，顺行六十甲子
        女命：1岁起壬申，逆行六十甲子
        """
        xiaoyun_list = []

        gan_start = "丙" if is_nan else "壬"
        zhi_start = "寅" if is_nan else "申"

        gan_index = self.GAN_LIST.index(gan_start)
        zhi_index = self.ZHI_LIST.index(zhi_start)

        for age in range(1, 121):
            if is_nan:
                g_idx = (gan_index + age - 1) % 10
                z_idx = (zhi_index + age - 1) % 12
            else:
                g_idx = (gan_index - age + 1) % 10
                z_idx = (zhi_index - age + 1) % 12

            ganzhi = self.GAN_LIST[g_idx] + self.ZHI_LIST[z_idx]
            xiaoyun_gan = self.GAN_LIST[g_idx]
            nayin = self._get_nayin(ganzhi)
            wuxing = self.bazi_calc.NAYIN_WUXING.get(nayin, "")
            ten_god = (
                self.bazi_calc._get_ten_god(year_gan, xiaoyun_gan) if year_gan else ""
            )

            xiaoyun_list.append(
                {
                    "age": age,
                    "ganzhi": ganzhi,
                    "nayin": nayin,
                    "wuxing": wuxing,
                    "ten_god": ten_god,
                }
            )

        return xiaoyun_list

    def _get_nayin(self, ganzhi: str) -> str:
        """获取纳音"""
        return self.bazi_calc._get_nayin(ganzhi)


def calculate_dayun_xiaoyun(
    bazi_result: Dict[str, Any],
    gender: str,
    birth_year: int,
    birth_month: int,
    birth_day: int,
    birth_hour: int = 12,
    birth_minute: int = 0,
) -> Dict[str, Any]:
    """
    便捷函数：计算大运小运

    参数:
        bazi_result: 八字排盘算法返回的结果
        gender: 性别 ("male" 或 "female")
        birth_year: 出生年份
        birth_month: 出生月份
        birth_day: 出生日期
        birth_hour: 出生小时
        birth_minute: 出生分钟

    返回:
        大运小运信息
    """
    calc = DayunXiaoyunCalculator()
    birth_solar = {
        "year": birth_year,
        "month": birth_month,
        "day": birth_day,
        "hour": birth_hour,
        "minute": birth_minute,
    }
    return calc.calculate(bazi_result, gender, birth_solar)


if __name__ == "__main__":
    import json

    print("=" * 60)
    print("=== 测试：八字排盘结果 ===")
    print("=" * 60)

    from 八字排盘算法 import calculate_bazi

    bazi_result = calculate_bazi(1990, 5, 15, 15, 30)
    print(
        f"八字: {bazi_result['year']} {bazi_result['month']} {bazi_result['day']} {bazi_result['hour']}"
    )
    print(f"年干: {bazi_result['year'][0]}")
    print(f"月柱: {bazi_result['month']}")

    print("\n" + "=" * 60)
    print("=== 测试：计算大运小运（男命） ===")
    print("=" * 60)

    dayun_result = calculate_dayun_xiaoyun(bazi_result, "male", 1990, 5, 15, 15, 30)
    print(f"大运方向: {dayun_result['direction']}")
    print(f"起运岁数: {dayun_result['start_age']}")

    print("\n【大运】")
    for d in dayun_result["dayun"][:4]:
        print(
            f"  {d['index']}: {d['ganzhi']} - {d['nayin']}({d['wuxing']}) - {d['position']} [{d['ji_xiong']}] 岁{d['start_age']}-{d['end_age']}"
        )

    print("\n【小运 前10年】")
    for x in dayun_result["xiaoyun"][:10]:
        print(f"  {x['age']}岁: {x['ganzhi']} - {x['nayin']}({x['wuxing']})")

    print("\n" + "=" * 60)
    print("=== 测试：计算大运小运（女命） ===")
    print("=" * 60)

    dayun_result_f = calculate_dayun_xiaoyun(bazi_result, "female", 1990, 5, 15, 15, 30)
    print(f"大运方向: {dayun_result_f['direction']}")
    print(f"起运岁数: {dayun_result_f['start_age']}")

    print("\n【大运】")
    for d in dayun_result_f["dayun"][:4]:
        print(
            f"  {d['index']}: {d['ganzhi']} - {d['nayin']}({d['wuxing']}) - {d['position']} [{d['ji_xiong']}] 岁{d['start_age']}-{d['end_age']}"
        )

    print("\n【小运 前10年】")
    for x in dayun_result_f["xiaoyun"][:10]:
        print(f"  {x['age']}岁: {x['ganzhi']} - {x['nayin']}({x['wuxing']})")
