# -*- coding: utf-8 -*-
"""
禄命法纳音五行十二长生旺衰算法模块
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


class NayinChangshengCalculator:
    """纳音五行十二长生旺衰计算器"""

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

    NAYIN_MAP = {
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

    def __init__(self):
        pass

    def get_nayin(self, ganzhi: str) -> str:
        """根据干支获取纳音"""
        for nayin, gz_list in self.NAYIN_MAP.items():
            if ganzhi in gz_list:
                return nayin
        return "未知"

    def get_changsheng_info(self, ganzhi: str, zhi: str) -> dict:
        """获取纳音五行对应的十二长生信息（天干自坐）"""
        nayin = self.get_nayin(ganzhi)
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

    def get_changsheng_by_gan(self, gan: str, zhi: str) -> dict:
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

    def calculate_pillar_changsheng(
        self, year_ganzhi: str, month_ganzhi: str, day_ganzhi: str, hour_ganzhi: str
    ) -> dict:
        """计算四柱天干自坐纳音十二长生"""
        return {
            "year": self.get_changsheng_info(year_ganzhi, year_ganzhi[1]),
            "month": self.get_changsheng_info(month_ganzhi, month_ganzhi[1]),
            "day": self.get_changsheng_info(day_ganzhi, day_ganzhi[1]),
            "hour": self.get_changsheng_info(hour_ganzhi, hour_ganzhi[1]),
        }

    def calculate_year_nayin_changsheng(
        self,
        year_ganzhi: str,
        year_nayin: str,
        month_ganzhi: str,
        day_ganzhi: str,
        hour_ganzhi: str,
    ) -> dict:
        """
        计算年柱纳音坐月日时三支的十二长生
        禄命法：以年柱纳音五行为基准，计算坐月、日、时三支的十二长生状态
        """
        return {
            "month_zhi": self.get_changsheng_by_nayin(year_nayin, month_ganzhi[1]),
            "day_zhi": self.get_changsheng_by_nayin(year_nayin, day_ganzhi[1]),
            "hour_zhi": self.get_changsheng_by_nayin(year_nayin, hour_ganzhi[1]),
        }

    def get_changsheng_by_nayin(self, nayin: str, zhi: str) -> dict:
        """根据纳音计算地支的十二长生（用于年纳音坐三支）"""
        wuxing = self.NAYIN_WUXING.get(nayin, "")
        changsheng_start = self.NAYIN_CHANGSHENG.get(wuxing, "")

        if not changsheng_start or not zhi:
            return {
                "nayin": nayin,
                "wuxing": wuxing,
                "position": "未知",
                "ji_xiong": "未知",
                "zhi": zhi,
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
            "zhi": zhi,
        }

    def summarize_ji_xiong(
        self, changsheng_dict: dict, pillar_keys: list, pillar_names: list = None
    ) -> dict:
        """汇总吉凶"""
        if pillar_names is None:
            pillar_names = pillar_keys

        ji_list = []
        ping_list = []
        xiong_list = []

        for key, name in zip(pillar_keys, pillar_names):
            if key in changsheng_dict:
                ji_x = changsheng_dict[key]["ji_xiong"]
                pos = changsheng_dict[key]["position"]
                if ji_x == "吉":
                    ji_list.append(f"{name}{pos}")
                elif ji_x == "平":
                    ping_list.append(f"{name}{pos}")
                elif ji_x == "凶":
                    xiong_list.append(f"{name}{pos}")

        return {"四贵_吉": ji_list, "四平_平": ping_list, "四凶_凶": xiong_list}


def print_changsheng_result(result: dict, year_nayin: str = None):
    """打印纳音十二长生结果"""
    if "pillar_changsheng" in result:
        cs = result["pillar_changsheng"]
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

        calc = NayinChangshengCalculator()
        ji_xiong = calc.summarize_ji_xiong(
            cs,
            ["year", "month", "day", "hour"],
            [
                result["year"][:1],
                result["month"][:1],
                result["day"][:1],
                result["hour"][:1],
            ],
        )

        if ji_xiong["四贵_吉"] or ji_xiong["四平_平"] or ji_xiong["四凶_凶"]:
            print("【吉凶总论】")
            if ji_xiong["四贵_吉"]:
                print(f"  四贵(吉): {', '.join(ji_xiong['四贵_吉'])}")
            if ji_xiong["四平_平"]:
                print(f"  四平(平): {', '.join(ji_xiong['四平_平'])}")
            if ji_xiong["四凶_凶"]:
                print(f"  四凶(凶): {', '.join(ji_xiong['四凶_凶'])}")

    if "nian_gan_changsheng" in result:
        ngcs = result["nian_gan_changsheng"]
        if year_nayin is None:
            year_nayin = "未知"
        print("【年干坐月日时三支纳音十二长生】")
        print(f"  年干{result['year'][0]}纳音{year_nayin}")
        print(
            f"  月支{result['month'][1]}: {ngcs['month_zhi']['nayin']}({ngcs['month_zhi']['wuxing']}) - {ngcs['month_zhi']['position']} [{ngcs['month_zhi']['ji_xiong']}]"
        )
        print(
            f"  日支{result['day'][1]}: {ngcs['day_zhi']['nayin']}({ngcs['day_zhi']['wuxing']}) - {ngcs['day_zhi']['position']} [{ngcs['day_zhi']['ji_xiong']}]"
        )
        print(
            f"  时支{result['hour'][1]}: {ngcs['hour_zhi']['nayin']}({ngcs['hour_zhi']['wuxing']}) - {ngcs['hour_zhi']['position']} [{ngcs['hour_zhi']['ji_xiong']}]"
        )

        calc = NayinChangshengCalculator()
        ji_xiong = calc.summarize_ji_xiong(
            ngcs, ["month_zhi", "day_zhi", "hour_zhi"], ["月", "日", "时"]
        )

        if ji_xiong["四贵_吉"] or ji_xiong["四平_平"] or ji_xiong["四凶_凶"]:
            print("【年干坐支吉凶总论】")
            if ji_xiong["四贵_吉"]:
                print(f"  四贵(吉): {', '.join(ji_xiong['四贵_吉'])}")
            if ji_xiong["四平_平"]:
                print(f"  四平(平): {', '.join(ji_xiong['四平_平'])}")
            if ji_xiong["四凶_凶"]:
                print(f"  四凶(凶): {', '.join(ji_xiong['四凶_凶'])}")


if __name__ == "__main__":
    calc = NayinChangshengCalculator()

    print("=" * 50)
    print("=== 测试：甲子/丙寅/戊辰/壬申 ===")
    print("=" * 50)
    result = {
        "year": "甲子",
        "month": "丙寅",
        "day": "戊辰",
        "hour": "壬申",
        "pillar_changsheng": calc.calculate_pillar_changsheng(
            "甲子", "丙寅", "戊辰", "壬申"
        ),
        "nian_gan_changsheng": calc.calculate_year_nayin_changsheng(
            "甲子", "海中金", "丙寅", "戊辰", "壬申"
        ),
    }
    print_changsheng_result(result, "海中金")

    print("\n" + "=" * 50)
    print("=== 测试：庚午/辛巳/庚辰/甲申 ===")
    print("=" * 50)
    result = {
        "year": "庚午",
        "month": "辛巳",
        "day": "庚辰",
        "hour": "甲申",
        "pillar_changsheng": calc.calculate_pillar_changsheng(
            "庚午", "辛巳", "庚辰", "甲申"
        ),
        "nian_gan_changsheng": calc.calculate_year_nayin_changsheng(
            "庚午", "路旁土", "辛巳", "庚辰", "甲申"
        ),
    }
    print_changsheng_result(result, "路旁土")
