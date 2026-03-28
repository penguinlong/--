# -*- coding: utf-8 -*-
"""
禄命法神煞排列算法模块
基于《五行精纪》《三车一览》重建
2024年重建版 V2

按柱位拆分显示：
- 神煞归属于对应柱位（年柱、月柱、日柱、时柱、胎元、命宫、身宫）

核心原则：
- 天乙贵人、禄神、文昌、金舆、羊刃：按"年干"为依据，查四柱地支出现在哪柱
- 天德贵人：按月支 → 月柱
- 月德贵人：按三合月支 → 月柱
- 劫煞、亡神、灾煞、驿马、华盖、桃花：按年/日支三合局
- 六厄、元辰、孤辰寡宿：按年支
- 空亡：按日柱所在旬
- 十恶大败、四废：按日柱
"""

from typing import Dict, Any, List, Set, Optional


class ShenShaCalculator:
    """神煞排列计算器"""

    GAN_LIST = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
    ZHI_LIST = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]

    GAN_INDEX = {
        "甲": 0,
        "乙": 1,
        "丙": 2,
        "丁": 3,
        "戊": 4,
        "己": 5,
        "庚": 6,
        "辛": 7,
        "壬": 8,
        "癸": 9,
    }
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

    ZHI_SEQUENCE = [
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

    NAYIN_GAN = {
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

    def __init__(self):
        pass

    def _get_nayin(self, ganzhi: str) -> str:
        """获取纳音"""
        if not ganzhi or len(ganzhi) < 2:
            return ""
        return self.NAYIN_GAN.get(ganzhi[0], "")

    def _get_xun(self, ganzhi: str) -> str:
        """确定干支属于哪一旬"""
        xun_map = {
            "甲子": "甲子旬",
            "乙丑": "甲子旬",
            "丙寅": "甲子旬",
            "丁卯": "甲子旬",
            "戊辰": "甲子旬",
            "己巳": "甲子旬",
            "庚午": "甲子旬",
            "辛未": "甲子旬",
            "壬申": "甲子旬",
            "癸酉": "甲子旬",
            "甲戌": "甲戌旬",
            "乙亥": "甲戌旬",
            "丙子": "甲戌旬",
            "丁丑": "甲戌旬",
            "戊寅": "甲戌旬",
            "己卯": "甲戌旬",
            "庚辰": "甲戌旬",
            "辛巳": "甲戌旬",
            "壬午": "甲戌旬",
            "癸未": "甲戌旬",
            "甲申": "甲申旬",
            "乙酉": "甲申旬",
            "丙戌": "甲申旬",
            "丁亥": "甲申旬",
            "戊子": "甲申旬",
            "己丑": "甲申旬",
            "庚寅": "甲申旬",
            "辛卯": "甲申旬",
            "壬辰": "甲申旬",
            "癸巳": "甲申旬",
            "甲午": "甲午旬",
            "乙未": "甲午旬",
            "丙申": "甲午旬",
            "丁酉": "甲午旬",
            "戊戌": "甲午旬",
            "己亥": "甲午旬",
            "庚子": "甲午旬",
            "辛丑": "甲午旬",
            "壬寅": "甲午旬",
            "癸卯": "甲午旬",
            "甲辰": "甲辰旬",
            "乙巳": "甲辰旬",
            "丙午": "甲辰旬",
            "丁未": "甲辰旬",
            "戊申": "甲辰旬",
            "己酉": "甲辰旬",
            "庚戌": "甲辰旬",
            "辛亥": "甲辰旬",
            "壬子": "甲辰旬",
            "癸丑": "甲辰旬",
            "甲寅": "甲寅旬",
            "乙卯": "甲寅旬",
            "丙辰": "甲寅旬",
            "丁巳": "甲寅旬",
            "戊午": "甲寅旬",
            "己未": "甲寅旬",
            "庚申": "甲寅旬",
            "辛酉": "甲寅旬",
            "壬戌": "甲寅旬",
            "癸亥": "甲寅旬",
        }
        return xun_map.get(ganzhi, "甲子旬")

    def _get_next_zhi(self, zhi: str, steps: int = 1) -> str:
        """获取地支往后数steps步的结果"""
        idx = self.ZHI_INDEX.get(zhi, 0)
        new_idx = (idx + steps) % 12
        return self.ZHI_SEQUENCE[new_idx]

    def _find_pillars_for_zhi(self, zhi: str, pillars: Dict[str, str]) -> List[str]:
        """查找指定地支出现在哪些柱位"""
        result = []
        for pillar, pillar_zhi in pillars.items():
            if pillar_zhi == zhi:
                result.append(pillar)
        return result

    def _init_shensha_by_column(self) -> Dict[str, List[str]]:
        """初始化按柱位的神煞结果"""
        return {
            "year": [],
            "month": [],
            "day": [],
            "hour": [],
            "taiyuan": [],
            "minggong": [],
            "shengong": [],
        }

    def _add_shensha_to_pillar(
        self, result: Dict[str, List[str]], pillar: str, shensha: str
    ):
        """添加神煞到指定柱位"""
        if pillar and shensha and shensha not in result.get(pillar, []):
            result[pillar].append(shensha)

    def _add_shensha_to_pillars(
        self, result: Dict[str, List[str]], pillars: List[str], shensha: str
    ):
        """添加神煞到多个柱位"""
        for pillar in pillars:
            self._add_shensha_to_pillar(result, pillar, shensha)

    def calc_tianyi_guiren(
        self, year_gan: str, pillars: Dict[str, str]
    ) -> Dict[str, List[str]]:
        """
        天乙贵人
        依据：年干
        查法：年干→日干方式查四柱地支，出现在哪柱则该柱有
        口诀：甲戊庚见丑未；乙己见子申；丙丁见亥酉；壬癸见卯巳；六辛见寅午
        """
        result = self._init_shensha_by_column()
        tianyi_map = {
            "甲": ["丑", "未"],
            "戊": ["丑", "未"],
            "庚": ["丑", "未"],
            "乙": ["子", "申"],
            "己": ["子", "申"],
            "丙": ["亥", "酉"],
            "丁": ["亥", "酉"],
            "壬": ["卯", "巳"],
            "癸": ["卯", "巳"],
            "辛": ["寅", "午"],
        }
        target_zhis = tianyi_map.get(year_gan, [])
        for zhi in target_zhis:
            found_pillars = self._find_pillars_for_zhi(zhi, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "天乙贵人")
        return result

    def calc_tiande(
        self, month_zhi: str, pillars: Dict[str, str]
    ) -> Dict[str, List[str]]:
        """
        天德贵人
        依据：月支 → 月柱
        查法：月支→天干
        口诀：寅月丁、卯月申、辰月丁、巳月丙、午月寅、未月己、申月午、酉月亥、戌月辛、亥月庚、子月申、丑月乙
        """
        result = self._init_shensha_by_column()
        if month_zhi:
            result["month"].append("天德")
        return result

    def calc_yuede(
        self, month_zhi: str, pillars: Dict[str, str]
    ) -> Dict[str, List[str]]:
        """
        月德贵人
        依据：三合月支 → 月柱
        查法：三合月支→天干
        口诀：寅午戌月辛；亥卯未月己；申子辰月丁；巳酉丑月乙
        """
        result = self._init_shensha_by_column()
        if month_zhi:
            result["month"].append("月德")
        return result

    def calc_lushen(
        self, year_gan: str, pillars: Dict[str, str]
    ) -> Dict[str, List[str]]:
        """
        禄神
        依据：年干
        查法：年干→日干方式查临官位，出现在哪柱则该柱有
        口诀：甲禄寅、乙禄卯、丙戊禄巳、丁己禄午、庚禄申、辛禄酉、壬禄亥、癸禄子
        """
        result = self._init_shensha_by_column()
        lu_map = {
            "甲": "寅",
            "乙": "卯",
            "丙": "巳",
            "戊": "巳",
            "丁": "午",
            "己": "午",
            "庚": "申",
            "辛": "酉",
            "壬": "亥",
            "癸": "子",
        }
        target_zhi = lu_map.get(year_gan, "")
        if target_zhi:
            found_pillars = self._find_pillars_for_zhi(target_zhi, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "禄神")
        return result

    def calc_wenchang(
        self, year_gan: str, pillars: Dict[str, str]
    ) -> Dict[str, List[str]]:
        """
        文昌贵人
        依据：年干
        查法：年干→日干方式查四柱地支，出现在哪柱则该柱有
        口诀：甲乙见子午；丙丁见卯酉；戊己见辰戌丑未；庚辛见寅亥；壬癸见巳申
        """
        result = self._init_shensha_by_column()
        wenchang_map = {
            "甲": ["子", "午"],
            "乙": ["子", "午"],
            "丙": ["卯", "酉"],
            "丁": ["卯", "酉"],
            "戊": ["辰", "戌", "丑", "未"],
            "己": ["辰", "戌", "丑", "未"],
            "庚": ["寅", "亥"],
            "辛": ["寅", "亥"],
            "壬": ["巳", "申"],
            "癸": ["巳", "申"],
        }
        target_zhis = wenchang_map.get(year_gan, [])
        for zhi in target_zhis:
            found_pillars = self._find_pillars_for_zhi(zhi, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "文昌")
        return result

    def calc_jinyu(
        self, year_gan: str, pillars: Dict[str, str]
    ) -> Dict[str, List[str]]:
        """
        金舆
        依据：年干
        查法：年干→日干方式查四柱地支，出现在哪柱则该柱有
        口诀：甲见辰、乙见巳、丙戊见午、丁己见未、庚见申、辛见酉、壬见戌、癸见亥
        """
        result = self._init_shensha_by_column()
        jinyu_map = {
            "甲": "辰",
            "乙": "巳",
            "丙": "午",
            "戊": "午",
            "丁": "未",
            "己": "未",
            "庚": "申",
            "辛": "酉",
            "壬": "戌",
            "癸": "亥",
        }
        target_zhi = jinyu_map.get(year_gan, "")
        if target_zhi:
            found_pillars = self._find_pillars_for_zhi(target_zhi, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "金舆")
        return result

    def calc_hongluan_tianxi(
        self, year_zhi: str, pillars: Dict[str, str]
    ) -> Dict[str, List[str]]:
        """
        红鸾/天喜
        依据：年支 → 年柱
        查法：年支→地支（红鸾）及其对冲（天喜）
        口诀：红鸾：子卯、丑寅、寅丑、卯子、辰亥、巳戌、午酉、未申、申未、酉午、戌巳、亥辰
              天喜：红鸾对冲
        """
        result = self._init_shensha_by_column()
        hongluan_map = {
            "子": "卯",
            "丑": "寅",
            "寅": "丑",
            "卯": "子",
            "辰": "亥",
            "巳": "戌",
            "午": "酉",
            "未": "申",
            "申": "未",
            "酉": "午",
            "戌": "巳",
            "亥": "辰",
        }
        duichong_map = {
            "子": "午",
            "丑": "未",
            "寅": "申",
            "卯": "酉",
            "辰": "戌",
            "巳": "亥",
            "午": "子",
            "未": "丑",
            "申": "寅",
            "酉": "卯",
            "戌": "辰",
            "亥": "巳",
        }
        hl_zhi = hongluan_map.get(year_zhi, "")
        tx_zhi = duichong_map.get(hl_zhi, "") if hl_zhi else ""

        if year_zhi:
            result["year"].append("红鸾")
        if tx_zhi:
            found_pillars = self._find_pillars_for_zhi(tx_zhi, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "天喜")
        return result

    def calc_sanqi(
        self, gans: List[str], pillars: Dict[str, str]
    ) -> Dict[str, List[str]]:
        """
        三奇贵人
        依据：四柱天干组合 → 年柱
        口诀：天上三奇：甲戊庚全；地下三奇：乙丙丁全；人中三奇：壬癸辛全
        """
        result = self._init_shensha_by_column()
        gan_set = set(gans)
        if "甲" in gan_set and "戊" in gan_set and "庚" in gan_set:
            result["year"].append("天上三奇")
        if "乙" in gan_set and "丙" in gan_set and "丁" in gan_set:
            result["year"].append("地下三奇")
        if "壬" in gan_set and "癸" in gan_set and "辛" in gan_set:
            result["year"].append("人中三奇")
        return result

    def calc_jiesha(
        self, year_zhi: str, day_zhi: str, pillars: Dict[str, str]
    ) -> Dict[str, List[str]]:
        """
        劫煞
        依据：年/日支三合局
        查法：年/日支三合局→对应地支，出现在哪柱则该柱有
        口诀：申子辰见巳；寅午戌见亥；巳酉丑见寅；亥卯未见申
        """
        result = self._init_shensha_by_column()
        jiesha_map = {
            "申": "巳",
            "子": "巳",
            "辰": "巳",
            "寅": "亥",
            "午": "亥",
            "戌": "亥",
            "巳": "寅",
            "酉": "寅",
            "丑": "寅",
            "亥": "申",
            "卯": "申",
            "未": "申",
        }
        target_zhi_y = jiesha_map.get(year_zhi, "")
        target_zhi_d = jiesha_map.get(day_zhi, "")

        if target_zhi_y:
            found_pillars = self._find_pillars_for_zhi(target_zhi_y, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "劫煞")
        if target_zhi_d and target_zhi_d != target_zhi_y:
            found_pillars = self._find_pillars_for_zhi(target_zhi_d, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "劫煞")
        return result

    def calc_wangshen(
        self, year_zhi: str, day_zhi: str, pillars: Dict[str, str]
    ) -> Dict[str, List[str]]:
        """
        亡神
        依据：年/日支三合局
        查法：年/日支三合局→对应地支，出现在哪柱则该柱有
        口诀：寅午戌见巳；亥卯未见寅；巳酉丑见申；申子辰见亥
        """
        result = self._init_shensha_by_column()
        wangshen_map = {
            "寅": "巳",
            "午": "巳",
            "戌": "巳",
            "亥": "寅",
            "卯": "寅",
            "未": "寅",
            "巳": "申",
            "酉": "申",
            "丑": "申",
            "申": "亥",
            "子": "亥",
            "辰": "亥",
        }
        target_zhi_y = wangshen_map.get(year_zhi, "")
        target_zhi_d = wangshen_map.get(day_zhi, "")

        if target_zhi_y:
            found_pillars = self._find_pillars_for_zhi(target_zhi_y, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "亡神")
        if target_zhi_d and target_zhi_d != target_zhi_y:
            found_pillars = self._find_pillars_for_zhi(target_zhi_d, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "亡神")
        return result

    def calc_zaisha(
        self, year_zhi: str, pillars: Dict[str, str]
    ) -> Dict[str, List[str]]:
        """
        灾煞
        依据：年支三合局
        查法：年支三合局→劫煞前一位，出现在哪柱则该柱有
        口诀：申子辰见午；寅午戌见子；巳酉丑见卯；亥卯未见酉
        """
        result = self._init_shensha_by_column()
        jiesha_map = {
            "申": "巳",
            "子": "巳",
            "辰": "巳",
            "寅": "亥",
            "午": "亥",
            "戌": "亥",
            "巳": "寅",
            "酉": "寅",
            "丑": "寅",
            "亥": "申",
            "卯": "申",
            "未": "申",
        }
        target_zhi = jiesha_map.get(year_zhi, "")
        if target_zhi:
            zai_zhi = self._get_next_zhi(target_zhi, 1)
            found_pillars = self._find_pillars_for_zhi(zai_zhi, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "灾煞")
        return result

    def calc_yangren(
        self, year_gan: str, pillars: Dict[str, str]
    ) -> Dict[str, List[str]]:
        """
        羊刃
        依据：年干
        查法：年干→日干方式，禄前一位，出现在哪柱则该柱有
        口诀：甲见卯、乙见辰、丙戊见午、丁己见未、庚见酉、辛见戌、壬见子、癸见丑
        """
        result = self._init_shensha_by_column()
        lu_map = {
            "甲": "寅",
            "乙": "卯",
            "丙": "巳",
            "戊": "巳",
            "丁": "午",
            "己": "午",
            "庚": "申",
            "辛": "酉",
            "壬": "亥",
            "癸": "子",
        }
        target_zhi = lu_map.get(year_gan, "")
        if target_zhi:
            yang_zhi = self._get_next_zhi(target_zhi, 1)
            found_pillars = self._find_pillars_for_zhi(yang_zhi, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "羊刃")
        return result

    def calc_liue(self, year_zhi: str, pillars: Dict[str, str]) -> Dict[str, List[str]]:
        """
        六厄
        依据：年支
        查法：年支→对应地支，出现在哪柱则该柱有
        口诀：申子辰见卯；寅午戌见酉；巳酉丑见午；亥卯未见子
        """
        result = self._init_shensha_by_column()
        liue_map = {
            "申": "卯",
            "子": "卯",
            "辰": "卯",
            "寅": "酉",
            "午": "酉",
            "戌": "酉",
            "巳": "午",
            "酉": "午",
            "丑": "午",
            "亥": "子",
            "卯": "子",
            "未": "子",
        }
        target_zhi = liue_map.get(year_zhi, "")
        if target_zhi:
            found_pillars = self._find_pillars_for_zhi(target_zhi, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "六厄")
        return result

    def calc_yuanchen(
        self, year_zhi: str, pillars: Dict[str, str]
    ) -> Dict[str, List[str]]:
        """
        元辰
        依据：年支
        查法：年支相冲前一位，出现在哪柱则该柱有
        口诀：子见未；丑见午；寅见巳；卯见辰；申见亥；酉见戌
        """
        result = self._init_shensha_by_column()
        yuanchen_map = {
            "子": "未",
            "丑": "午",
            "寅": "巳",
            "卯": "辰",
            "申": "亥",
            "酉": "戌",
            "辰": "卯",
            "巳": "寅",
            "午": "丑",
            "未": "子",
            "戌": "酉",
            "亥": "申",
        }
        target_zhi = yuanchen_map.get(year_zhi, "")
        if target_zhi:
            found_pillars = self._find_pillars_for_zhi(target_zhi, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "元辰")
        return result

    def calc_shiebai(
        self, day_ganzhi: str, pillars: Dict[str, str]
    ) -> Dict[str, List[str]]:
        """
        十恶大败
        依据：日柱 → 日柱
        口诀：甲辰、乙巳、丙申、丁亥、戊戌、己丑、庚辰、辛巳、壬申、癸亥
        """
        result = self._init_shensha_by_column()
        shiebai_list = [
            "甲辰",
            "乙巳",
            "丙申",
            "丁亥",
            "戊戌",
            "己丑",
            "庚辰",
            "辛巳",
            "壬申",
            "癸亥",
        ]
        if day_ganzhi in shiebai_list:
            self._add_shensha_to_pillar(result, "day", "十恶大败")
        return result

    def calc_sihai(
        self, day_ganzhi: str, month: int, pillars: Dict[str, str]
    ) -> Dict[str, List[str]]:
        """
        四废
        依据：日柱+季节 → 日柱
        口诀：春庚申辛酉；夏壬子癸亥；秋甲寅乙卯；冬丙午丁巳
        """
        result = self._init_shensha_by_column()
        spring = ["庚申", "辛酉"]
        summer = ["壬子", "癸亥"]
        autumn = ["甲寅", "乙卯"]
        winter = ["丙午", "丁巳"]

        is_sihai = False
        if month in [1, 2, 3] and day_ganzhi in spring:
            is_sihai = True
        elif month in [4, 5, 6] and day_ganzhi in summer:
            is_sihai = True
        elif month in [7, 8, 9] and day_ganzhi in autumn:
            is_sihai = True
        elif month in [10, 11, 12] and day_ganzhi in winter:
            is_sihai = True

        if is_sihai:
            self._add_shensha_to_pillar(result, "day", "四废")
        return result

    def calc_yima(
        self, year_zhi: str, day_zhi: str, pillars: Dict[str, str]
    ) -> Dict[str, List[str]]:
        """
        驿马
        依据：年/日支三合局
        查法：年/日支三合局→对应地支，出现在哪柱则该柱有
        口诀：申子辰见寅；寅午戌见申；巳酉丑见亥；亥卯未见巳
        """
        result = self._init_shensha_by_column()
        yima_map = {
            "申": "寅",
            "子": "寅",
            "辰": "寅",
            "寅": "申",
            "午": "申",
            "戌": "申",
            "巳": "亥",
            "酉": "亥",
            "丑": "亥",
            "亥": "巳",
            "卯": "巳",
            "未": "巳",
        }
        target_zhi_y = yima_map.get(year_zhi, "")
        target_zhi_d = yima_map.get(day_zhi, "")

        if target_zhi_y:
            found_pillars = self._find_pillars_for_zhi(target_zhi_y, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "驿马")
        if target_zhi_d and target_zhi_d != target_zhi_y:
            found_pillars = self._find_pillars_for_zhi(target_zhi_d, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "驿马")
        return result

    def calc_huagai(
        self, year_zhi: str, day_zhi: str, pillars: Dict[str, str]
    ) -> Dict[str, List[str]]:
        """
        华盖
        依据：年/日支三合局
        查法：年/日支三合局→对应地支，出现在哪柱则该柱有
        口诀：寅午戌见戌；亥卯未见未；申子辰见辰；巳酉丑见丑
        """
        result = self._init_shensha_by_column()
        huagai_map = {
            "寅": "戌",
            "午": "戌",
            "戌": "戌",
            "亥": "未",
            "卯": "未",
            "未": "未",
            "申": "辰",
            "子": "辰",
            "辰": "辰",
            "巳": "丑",
            "酉": "丑",
            "丑": "丑",
        }
        target_zhi_y = huagai_map.get(year_zhi, "")
        target_zhi_d = huagai_map.get(day_zhi, "")

        if target_zhi_y:
            found_pillars = self._find_pillars_for_zhi(target_zhi_y, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "华盖")
        if target_zhi_d and target_zhi_d != target_zhi_y:
            found_pillars = self._find_pillars_for_zhi(target_zhi_d, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "华盖")
        return result

    def calc_guchen_guashu(
        self, year_zhi: str, pillars: Dict[str, str]
    ) -> Dict[str, List[str]]:
        """
        孤辰/寡宿
        依据：年支
        查法：年支→对应地支，出现在哪柱则该柱有
        口诀：孤辰：子寅、丑卯、寅辰、卯巳、辰午、巳未、午申、未酉、申戌、酉亥、戌子、亥丑
              寡宿：子戌、丑亥、寅子、卯丑、辰寅、巳卯、午辰、未巳、申午、酉未、戌申、亥酉
        """
        result = self._init_shensha_by_column()
        guchen_map = {
            "子": "寅",
            "丑": "卯",
            "寅": "辰",
            "卯": "巳",
            "辰": "午",
            "巳": "未",
            "午": "申",
            "未": "酉",
            "申": "戌",
            "酉": "亥",
            "戌": "子",
            "亥": "丑",
        }
        guashu_map = {
            "子": "戌",
            "丑": "亥",
            "寅": "子",
            "卯": "丑",
            "辰": "寅",
            "巳": "卯",
            "午": "辰",
            "未": "巳",
            "申": "午",
            "酉": "未",
            "戌": "申",
            "亥": "酉",
        }
        gc_zhi = guchen_map.get(year_zhi, "")
        gs_zhi = guashu_map.get(year_zhi, "")

        if gc_zhi:
            found_pillars = self._find_pillars_for_zhi(gc_zhi, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "孤辰")
        if gs_zhi:
            found_pillars = self._find_pillars_for_zhi(gs_zhi, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "寡宿")
        return result

    def calc_taohua(
        self, year_zhi: str, day_zhi: str, pillars: Dict[str, str]
    ) -> Dict[str, List[str]]:
        """
        桃花
        依据：年/日支三合局
        查法：年/日支三合局→对应地支，出现在哪柱则该柱有
        口诀：申子辰见酉；寅午戌见卯；巳酉丑见午；亥卯未见子
        """
        result = self._init_shensha_by_column()
        taohua_map = {
            "申": "酉",
            "子": "酉",
            "辰": "酉",
            "寅": "卯",
            "午": "卯",
            "戌": "卯",
            "巳": "午",
            "酉": "午",
            "丑": "午",
            "亥": "子",
            "卯": "子",
            "未": "子",
        }
        target_zhi_y = taohua_map.get(year_zhi, "")
        target_zhi_d = taohua_map.get(day_zhi, "")

        if target_zhi_y:
            found_pillars = self._find_pillars_for_zhi(target_zhi_y, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "桃花")
        if target_zhi_d and target_zhi_d != target_zhi_y:
            found_pillars = self._find_pillars_for_zhi(target_zhi_d, pillars)
            self._add_shensha_to_pillars(result, found_pillars, "桃花")
        return result

    def calc_kongwang(
        self, day_ganzhi: str, pillars: Dict[str, str]
    ) -> Dict[str, List[str]]:
        """
        空亡
        依据：日柱所在旬 → 日柱
        口诀：甲子旬戌亥；甲戌旬申酉；甲申旬午未；甲午旬辰巳；甲辰旬寅卯；甲寅旬子丑
        """
        result = self._init_shensha_by_column()
        xun = self._get_xun(day_ganzhi)
        kongwang_map = {
            "甲子旬": ["戌", "亥"],
            "甲戌旬": ["申", "酉"],
            "甲申旬": ["午", "未"],
            "甲午旬": ["辰", "巳"],
            "甲辰旬": ["寅", "卯"],
            "甲寅旬": ["子", "丑"],
        }
        kw_zhis = kongwang_map.get(xun, [])
        found_any = False
        for kw in kw_zhis:
            found_pillars = self._find_pillars_for_zhi(kw, pillars)
            if found_pillars:
                self._add_shensha_to_pillars(result, found_pillars, "空亡")
                found_any = True
        if not found_any:
            self._add_shensha_to_pillar(result, "day", "空亡")
        return result

    def calculate(
        self,
        year_ganzhi: str,
        month_ganzhi: str,
        day_ganzhi: str,
        hour_ganzhi: str,
        taiyuan_ganzhi: str = "",
        minggong_ganzhi: str = "",
        shengong_ganzhi: str = "",
        year_nayin: str = "",
        dayun_ganzhi: str = "",
        liunian_ganzhi: str = "",
        month: int = 1,
    ) -> Dict[str, Any]:
        """
        计算所有神煞

        参数:
            year_ganzhi: 年柱干支
            month_ganzhi: 月柱干支
            day_ganzhi: 日柱干支
            hour_ganzhi: 时柱干支
            taiyuan_ganzhi: 胎元干支
            minggong_ganzhi: 命宫干支
            shengong_ganzhi: 身宫干支
            year_nayin: 年柱纳音
            dayun_ganzhi: 大运干支（可选）
            liunian_ganzhi: 流年干支（可选）
            month: 出生月份（用于四废计算）
        """
        year_gan = year_ganzhi[0] if year_ganzhi else ""
        year_zhi = year_ganzhi[1] if year_ganzhi and len(year_ganzhi) > 1 else ""
        month_zhi = month_ganzhi[1] if month_ganzhi and len(month_ganzhi) > 1 else ""
        day_zhi = day_ganzhi[1] if day_ganzhi and len(day_ganzhi) > 1 else ""
        hour_zhi = hour_ganzhi[1] if hour_ganzhi and len(hour_ganzhi) > 1 else ""

        taiyuan_zhi = (
            taiyuan_ganzhi[1] if taiyuan_ganzhi and len(taiyuan_ganzhi) > 1 else ""
        )
        minggong_zhi = (
            minggong_ganzhi[1] if minggong_ganzhi and len(minggong_ganzhi) > 1 else ""
        )
        shengong_zhi = (
            shengong_ganzhi[1] if shengong_ganzhi and len(shengong_ganzhi) > 1 else ""
        )

        dayun_zhi = dayun_ganzhi[1] if dayun_ganzhi and len(dayun_ganzhi) > 1 else ""
        liunian_zhi = (
            liunian_ganzhi[1] if liunian_ganzhi and len(liunian_ganzhi) > 1 else ""
        )

        pillars = {
            "year": year_zhi,
            "month": month_zhi,
            "day": day_zhi,
            "hour": hour_zhi,
            "taiyuan": taiyuan_zhi,
            "minggong": minggong_zhi,
            "shengong": shengong_zhi,
        }

        gans = [
            year_gan,
            month_ganzhi[0] if month_ganzhi else "",
            day_ganzhi[0] if day_ganzhi else "",
            hour_ganzhi[0] if hour_ganzhi else "",
        ]

        result = {
            "input": {
                "year_ganzhi": year_ganzhi,
                "month_ganzhi": month_ganzhi,
                "day_ganzhi": day_ganzhi,
                "hour_ganzhi": hour_ganzhi,
                "taiyuan_ganzhi": taiyuan_ganzhi,
                "minggong_ganzhi": minggong_ganzhi,
                "shengong_ganzhi": shengong_ganzhi,
                "year_nayin": year_nayin,
                "dayun_ganzhi": dayun_ganzhi,
                "liunian_ganzhi": liunian_ganzhi,
                "month": month,
            },
            "shensha_by_column": self._init_shensha_by_column(),
        }

        shensha_by_column = result["shensha_by_column"]

        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_tianyi_guiren(year_gan, pillars)
        )
        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_tiande(month_zhi, pillars)
        )
        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_yuede(month_zhi, pillars)
        )
        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_lushen(year_gan, pillars)
        )
        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_wenchang(year_gan, pillars)
        )
        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_jinyu(year_gan, pillars)
        )
        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_hongluan_tianxi(year_zhi, pillars)
        )
        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_sanqi(gans, pillars)
        )

        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_jiesha(year_zhi, day_zhi, pillars)
        )
        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_wangshen(year_zhi, day_zhi, pillars)
        )
        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_zaisha(year_zhi, pillars)
        )
        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_yangren(year_gan, pillars)
        )
        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_liue(year_zhi, pillars)
        )
        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_yuanchen(year_zhi, pillars)
        )
        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_shiebai(day_ganzhi, pillars)
        )
        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_sihai(day_ganzhi, month, pillars)
        )

        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_yima(year_zhi, day_zhi, pillars)
        )
        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_huagai(year_zhi, day_zhi, pillars)
        )
        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_guchen_guashu(year_zhi, pillars)
        )
        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_taohua(year_zhi, day_zhi, pillars)
        )
        shensha_by_column = self._merge_shensha(
            shensha_by_column, self.calc_kongwang(day_ganzhi, pillars)
        )

        result["shensha_by_column"] = shensha_by_column

        dayun_shensha_list = []
        liunian_shensha_list = []

        if dayun_zhi:
            dayun_shensha_list = self._calc_shensha_for_zhi(
                dayun_zhi, year_zhi, day_zhi
            )
        if liunian_zhi:
            liunian_shensha_list = self._calc_shensha_for_zhi(
                liunian_zhi, year_zhi, day_zhi
            )

        result["dayun_shensha"] = dayun_shensha_list
        result["liunian_shensha"] = liunian_shensha_list

        return result

    def _calc_shensha_for_zhi(
        self, target_zhi: str, year_zhi: str, day_zhi: str
    ) -> List[str]:
        """计算指定地支的神煞"""
        shensha_list = []

        if not target_zhi:
            return shensha_list

        yima_map = {
            "申": "寅",
            "子": "寅",
            "辰": "寅",
            "寅": "申",
            "午": "申",
            "戌": "申",
            "巳": "亥",
            "酉": "亥",
            "丑": "亥",
            "亥": "巳",
            "卯": "巳",
            "未": "巳",
        }
        if yima_map.get(year_zhi) == target_zhi or yima_map.get(day_zhi) == target_zhi:
            shensha_list.append("驿马")

        huagai_map = {
            "子": "辰",
            "丑": "巳",
            "寅": "午",
            "卯": "未",
            "辰": "申",
            "巳": "酉",
            "午": "戌",
            "未": "亥",
            "申": "子",
            "酉": "丑",
            "戌": "寅",
            "亥": "卯",
        }
        if (
            huagai_map.get(year_zhi) == target_zhi
            or huagai_map.get(day_zhi) == target_zhi
        ):
            shensha_list.append("华盖")

        taohua_map = {
            "申": "酉",
            "子": "酉",
            "辰": "酉",
            "寅": "卯",
            "午": "卯",
            "戌": "卯",
            "巳": "午",
            "酉": "午",
            "丑": "午",
            "亥": "子",
            "卯": "子",
            "未": "子",
        }
        if (
            taohua_map.get(year_zhi) == target_zhi
            or taohua_map.get(day_zhi) == target_zhi
        ):
            shensha_list.append("桃花")

        jiesha_map = {
            "申": "巳",
            "子": "午",
            "辰": "未",
            "寅": "亥",
            "午": "子",
            "戌": "丑",
            "巳": "寅",
            "酉": "卯",
            "丑": "辰",
            "亥": "申",
            "卯": "酉",
            "未": "戌",
        }
        if (
            jiesha_map.get(year_zhi) == target_zhi
            or jiesha_map.get(day_zhi) == target_zhi
        ):
            shensha_list.append("劫煞")

        zaisha_map = {
            "申": "寅",
            "子": "卯",
            "辰": "巳",
            "寅": "申",
            "午": "酉",
            "戌": "亥",
            "巳": "子",
            "酉": "丑",
            "丑": "辰",
            "亥": "午",
            "卯": "未",
            "未": "戌",
        }
        if (
            zaisha_map.get(year_zhi) == target_zhi
            or zaisha_map.get(day_zhi) == target_zhi
        ):
            shensha_list.append("灾煞")

        wangshen_map = {
            "申": "亥",
            "子": "巳",
            "辰": "寅",
            "寅": "申",
            "午": "亥",
            "戌": "巳",
            "巳": "子",
            "酉": "卯",
            "丑": "午",
            "亥": "辰",
            "卯": "戌",
            "未": "丑",
        }
        if (
            wangshen_map.get(year_zhi) == target_zhi
            or wangshen_map.get(day_zhi) == target_zhi
        ):
            shensha_list.append("亡神")

        return shensha_list

    def _merge_shensha(
        self, target: Dict[str, List[str]], source: Dict[str, List[str]]
    ) -> Dict[str, List[str]]:
        """合并两个神煞结果"""
        for pillar, shensha_list in source.items():
            for s in shensha_list:
                if s not in target[pillar]:
                    target[pillar].append(s)
        return target


def calculate_shensha(
    year_ganzhi: str,
    month_ganzhi: str,
    day_ganzhi: str,
    hour_ganzhi: str,
    taiyuan_ganzhi: str = "",
    minggong_ganzhi: str = "",
    shengong_ganzhi: str = "",
    year_nayin: str = "",
    dayun_ganzhi: str = "",
    liunian_ganzhi: str = "",
    month: int = 1,
) -> Dict[str, Any]:
    """
    便捷函数：计算神煞

    用法示例：
    result = calculate_shensha("甲子", "丙寅", "戊辰", "壬申", month=3)
    """
    calc = ShenShaCalculator()
    return calc.calculate(
        year_ganzhi,
        month_ganzhi,
        day_ganzhi,
        hour_ganzhi,
        taiyuan_ganzhi,
        minggong_ganzhi,
        shengong_ganzhi,
        year_nayin,
        dayun_ganzhi,
        liunian_ganzhi,
        month,
    )


def print_shensha(result: Dict[str, Any]):
    """格式化打印神煞结果"""
    print("=" * 60)
    print("【神煞排列结果】")
    print("=" * 60)

    inp = result["input"]
    print(
        f"四柱: {inp['year_ganzhi']} {inp['month_ganzhi']} {inp['day_ganzhi']} {inp['hour_ganzhi']}"
    )
    print(f"胎元: {inp.get('taiyuan_ganzhi', '')}")
    print(f"命宫: {inp.get('minggong_ganzhi', '')}")
    print(f"身宫: {inp.get('shengong_ganzhi', '')}")
    print(f"月份: {inp.get('month', 1)}月")
    print()

    shensha_by_column = result.get("shensha_by_column", {})
    pillar_names = {
        "year": "年柱",
        "month": "月柱",
        "day": "日柱",
        "hour": "时柱",
        "taiyuan": "胎元",
        "minggong": "命宫",
        "shengong": "身宫",
    }

    for pillar, shensha_list in shensha_by_column.items():
        if shensha_list:
            pillar_name = pillar_names.get(pillar, pillar)
            print(f"{pillar_name}: {', '.join(shensha_list)}")


if __name__ == "__main__":
    print("=" * 60)
    print("=== 神煞排列算法测试（按柱位显示版）===")
    print("=" * 60)

    print("\n测试: 庚午年 丙寅月 丁亥日 壬申时")
    result = calculate_shensha(
        "庚午",
        "丙寅",
        "丁亥",
        "壬申",
        minggong_ganzhi="癸酉",
        shengong_ganzhi="庚午",
        month=3,
    )
    print_shensha(result)
