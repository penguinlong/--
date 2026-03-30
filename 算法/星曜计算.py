# -*- coding: utf-8 -*-
"""
星曜计算模块 - 果老星宗七政四余
实现命宫、身宫、命度、身度的计算
基于太阳、太阴运行规律
"""

import math
from typing import Tuple

# 地支序号（1-12，子=1）
ZHI_INDEX = {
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
ZHI_LIST = ["", "子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]

# 黄道十二宫对应地支（按果老星宗排列）
# 果老星宗以子丑为子宫，寅亥为亥宫，其余类推
HUANGDAO_ZHI = {
    1: "子",  # 子宫
    2: "丑",  # 丑宫
    3: "寅",  # 寅宫
    4: "卯",  # 卯宫
    5: "辰",  # 辰宫
    6: "巳",  # 巳宫
    7: "午",  # 午宫
    8: "未",  # 未宫
    9: "申",  # 申宫
    10: "酉",  # 酉宫
    11: "戌",  # 戌宫
    12: "亥",  # 亥宫
}


def julian_day(
    year: int, month: int, day: int, hour: int = 0, minute: int = 0
) -> float:
    """计算儒略日"""
    if month <= 2:
        year -= 1
        month += 12
    A = int(year / 100)
    B = 2 - A + int(A / 4)
    JD = (
        int(365.25 * (year + 4716))
        + int(30.6001 * (month + 1))
        + day
        + hour / 24.0
        + minute / 1440.0
        + B
        - 1524.5
    )
    return JD


def sun_position(jd: float) -> Tuple[int, float]:
    """计算太阳黄经及所在宫度

    返回: (宫序号1-12, 度数0-29)
    使用简化的天文算法计算太阳黄经
    """
    D = jd - 2451545.0
    L = (280.460 + 0.9856474 * D) % 360
    g = (357.528 + 0.9856003 * D) % 360
    Lambda = (
        L + 1.915 * math.sin(math.radians(g)) + 0.020 * math.sin(math.radians(2 * g))
    ) % 360

    degree_in_zodiac = Lambda % 30
    palace = int(Lambda / 30) + 1
    return palace, degree_in_zodiac


def moon_position(jd: float) -> Tuple[int, float]:
    """计算月亮黄经及所在宫度

    返回: (宫序号1-12, 度数0-29)
    使用简化的天文算法计算月亮黄经
    """
    D = jd - 2451545.0
    L = (218.317 + 13.396992 * D) % 360
    moon_anomaly = (134.963 + 13.064993 * D) % 360
    Lambda = L + 6.289 * math.sin(math.radians(moon_anomaly))
    Lambda = Lambda % 360

    degree_in_zodiac = Lambda % 30
    palace = int(Lambda / 30) + 1
    return palace, degree_in_zodiac


def get_sun_position(
    year: int, month: int, day: int, hour: int, minute: int
) -> Tuple[str, float]:
    """获取太阳宫位和度数

    Args:
        year, month, day, hour, minute: 出生时间

    Returns:
        (地支, 度数) 如 ("酉", 15.5)
    """
    jd = julian_day(year, month, day, hour, minute)
    palace, degree = sun_position(jd)
    zhi = HUANGDAO_ZHI[palace]
    return zhi, degree


def get_moon_position(
    year: int, month: int, day: int, hour: int, minute: int
) -> Tuple[str, float]:
    """获取月亮宫位和度数

    Args:
        year, month, day, hour, minute: 出生时间

    Returns:
        (地支, 度数) 如 ("卯", 22.3)
    """
    jd = julian_day(year, month, day, hour, minute)
    palace, degree = moon_position(jd)
    zhi = HUANGDAO_ZHI[palace]
    return zhi, degree


def calculate_minggong_guolao(hour_zhi: str, sun_zhi: str, sun_degree: float) -> str:
    """计算命宫（果老星宗法：时加太阳，顺数至卯）

    公式：命宫 = (太阳宫序号 + 生时序号 - 4) mod 12
    减4是因为卯为4，数到卯即止

    Args:
        hour_zhi: 出生时辰地支
        sun_zhi: 太阳所在宫位地支
        sun_degree: 太阳度数（用于命度）

    Returns:
        命宫干支
    """
    hour_num = ZHI_INDEX.get(hour_zhi, 1)
    sun_num = ZHI_INDEX.get(sun_zhi, 1)

    minggong_num = (sun_num + hour_num - 4) % 12
    if minggong_num == 0:
        minggong_num = 12

    minggong_zhi = ZHI_LIST[minggong_num]
    return minggong_zhi


def calculate_shengong_guolao(hour_zhi: str, moon_zhi: str, moon_degree: float) -> str:
    """计算身宫（果老星宗法：时加太阴，逆数至酉）

    公式：身宫 = (太阴宫序号 + 生时序号 + 2) mod 12
    加2是因为逆数到酉，酉为10，需要调整

    Args:
        hour_zhi: 出生时辰地支
        moon_zhi: 月亮所在宫位地支
        moon_degree: 月亮度数（用于身度）

    Returns:
        身宫干支
    """
    hour_num = ZHI_INDEX.get(hour_zhi, 1)
    moon_num = ZHI_INDEX.get(moon_zhi, 1)

    shengong_num = (moon_num + hour_num + 2) % 12
    if shengong_num == 0:
        shengong_num = 12

    shengong_zhi = ZHI_LIST[shengong_num]
    return shengong_zhi


if __name__ == "__main__":
    print("星曜计算测试")
    print("=" * 50)

    test_year, test_month, test_day = 1990, 5, 15
    test_hour, test_minute = 12, 30

    sun_zhi, sun_deg = get_sun_position(
        test_year, test_month, test_day, test_hour, test_minute
    )
    moon_zhi, moon_deg = get_moon_position(
        test_year, test_month, test_day, test_hour, test_minute
    )

    print(
        f"测试时间: {test_year}年{test_month}月{test_day}日 {test_hour}时{test_minute}分"
    )
    print(f"太阳位置: {sun_zhi}宫 {sun_deg:.2f}度")
    print(f"月亮位置: {moon_zhi}宫 {moon_deg:.2f}度")
    print()

    print("命宫计算示例:")
    print(f"  太阳在{sun_zhi}宫，午时出生")
    minggong = calculate_minggong_guolao("午", sun_zhi, sun_deg)
    print(f"  命宫 = {minggong}宫")
    print()

    print("身宫计算示例:")
    print(f"  月亮在{moon_zhi}宫，午时出生")
    shengong = calculate_shengong_guolao("午", moon_zhi, moon_deg)
    print(f"  身宫 = {shengong}宫")
