# -*- coding: utf-8 -*-
"""
禄命法神煞排列算法模块
基于《五行精纪》《三车一览》总结的神煞排法
支持年柱纳音、年支、日干为核心的排煞方法

输出格式：按柱位分类，吉神/凶神分别列出（去重）
"""

from typing import Dict, Any, List, Set, Optional


class ShenShaCalculator:
    """神煞排列计算器"""
    
    GAN_LIST = ["甲", "乙", "丙", "丁", "戊", "己", "庚", "辛", "壬", "癸"]
    ZHI_LIST = ["子", "丑", "寅", "卯", "辰", "巳", "午", "未", "申", "酉", "戌", "亥"]
    
    ZHI_INDEX = {"子": 0, "丑": 1, "寅": 2, "卯": 3, "辰": 4, "巳": 5, 
                 "午": 6, "未": 7, "申": 8, "酉": 9, "戌": 10, "亥": 11}
    
    NAYIN_WUXING = {
        "海中金": "金", "炉中火": "火", "大林木": "木",
        "路旁土": "土", "剑锋金": "金", "山头火": "火",
        "涧下水": "水", "城头土": "土", "白蜡金": "金",
        "杨柳木": "木", "井泉水": "水", "屋上土": "土",
        "霹雳火": "火", "松柏木": "木", "长流水": "水",
        "砂石金": "金", "山下火": "火", "平地木": "木",
        "壁上土": "土", "金箔金": "金", "覆灯火": "火",
        "天河水": "水", "大驿土": "土", "钗钏金": "金",
        "桑柘木": "木", "大溪水": "水", "砂石土": "土",
        "天上火": "火", "石榴木": "木", "大海水": "水",
        "泉中水": "水"
    }
    
    NAYIN_GAN = {
        "甲": "大林木", "乙": "大林木",
        "丙": "山头火", "丁": "山头火",
        "戊": "城头土", "己": "城头土",
        "庚": "剑锋金", "辛": "剑锋金",
        "壬": "涧下水", "癸": "涧下水"
    }
    
    def __init__(self):
        pass
    
    def _get_nayin(self, ganzhi: str) -> str:
        """获取纳音"""
        if not ganzhi or len(ganzhi) < 2:
            return ""
        return self.NAYIN_GAN.get(ganzhi[0], "")
    
    def _get_wuxing(self, nayin: str) -> str:
        """获取五行"""
        return self.NAYIN_WUXING.get(nayin, "")
    
    def _add_shensha(self, result: Dict[str, Set[str]], category: str, shensha: str):
        """添加神煞到结果集"""
        if shensha:
            result[category].add(shensha)
    
    def _add_shensha_list(self, result: Dict[str, Set[str]], category: str, shensha_list: List[str]):
        """批量添加神煞"""
        for s in shensha_list:
            if s:
                result[category].add(s)
    
    # ==================== 吉神计算 ====================
    
    def calc_tianyi_guiren(self, gan: str) -> Set[str]:
        """天乙贵人"""
        result = set()
        guiren_map = {
            "甲": ["丑", "未"], "戊": ["丑", "未"], "庚": ["丑", "未"],
            "乙": ["子", "申"], "己": ["子", "申"],
            "丙": ["亥", "酉"], "丁": ["亥", "酉"],
            "壬": ["卯", "巳"], "癸": ["卯", "巳"],
            "辛": ["午", "寅"]
        }
        zhis = guiren_map.get(gan, [])
        for zhi in zhis:
            result.add(f"天乙贵人{zhi}")
        return result
    
    def calc_tiande(self, month_zhi: str) -> Set[str]:
        """天德"""
        result = set()
        tiande_map = {
            "寅": "丁", "卯": "壬", "辰": "壬", "巳": "辛",
            "午": "亥", "未": "甲", "申": "癸", "酉": "寅",
            "戌": "丙", "亥": "乙", "子": "巳", "丑": "庚"
        }
        gan = tiande_map.get(month_zhi, "")
        if gan:
            result.add(f"天德{gan}")
        return result
    
    def calc_yuede(self, month_zhi: str) -> Set[str]:
        """月德"""
        result = set()
        yuede_map = {
            "寅": "丙", "午": "丙", "戌": "丙",
            "申": "壬", "子": "壬", "辰": "壬",
            "亥": "甲", "卯": "甲", "未": "甲",
            "巳": "庚", "酉": "庚", "丑": "庚"
        }
        gan = yuede_map.get(month_zhi, "")
        if gan:
            result.add(f"月德{gan}")
        return result
    
    def calc_lushen(self, gan: str) -> Set[str]:
        """禄神"""
        result = set()
        lu_map = {
            "甲": "寅", "乙": "卯", "丙": "巳", "戊": "巳",
            "丁": "午", "己": "午", "庚": "申", "辛": "酉",
            "壬": "亥", "癸": "子"
        }
        zhi = lu_map.get(gan, "")
        if zhi:
            result.add(f"禄神{gan}{zhi}")
        return result
    
    def calc_yima(self, year_zhi: str) -> Set[str]:
        """驿马"""
        result = set()
        yima_map = {
            "寅": "申", "午": "申", "戌": "申",
            "巳": "亥", "酉": "亥", "丑": "亥",
            "申": "寅", "子": "寅", "辰": "寅",
            "亥": "巳", "卯": "巳", "未": "巳"
        }
        zhi = yima_map.get(year_zhi, "")
        if zhi:
            result.add(f"驿马{zhi}")
        return result
    
    def calc_wenchang(self, day_gan: str) -> Set[str]:
        """文昌"""
        result = set()
        wenchang_map = {
            "甲": "巳", "乙": "午",
            "丙": "申", "戊": "申",
            "丁": "酉", "己": "酉",
            "庚": "亥", "辛": "子",
            "壬": "寅", "癸": "卯"
        }
        zhi = wenchang_map.get(day_gan, "")
        if zhi:
            result.add(f"文昌{day_gan}{zhi}")
        return result
    
    def calc_wenxing(self, year_gan: str) -> Set[str]:
        """文星"""
        result = set()
        wenxing_map = {
            "甲": "子", "乙": "午",
            "丙": "卯", "丁": "酉",
            "戊": ["辰", "戌", "丑", "未"],
            "己": ["辰", "戌", "丑", "未"],
            "庚": "寅", "辛": "亥",
            "壬": "巳", "癸": "申"
        }
        val = wenxing_map.get(year_gan, [])
        if isinstance(val, str):
            val = [val]
        for zhi in val:
            result.add(f"文星{year_gan}{zhi}")
        return result
    
    def calc_huagai(self, year_zhi: str) -> Set[str]:
        """华盖"""
        result = set()
        huagai_map = {
            "寅": "戌", "午": "戌", "戌": "戌",
            "亥": "未", "卯": "未", "未": "未",
            "申": "辰", "子": "辰", "辰": "辰",
            "巳": "丑", "酉": "丑", "丑": "丑"
        }
        zhi = huagai_map.get(year_zhi, "")
        if zhi:
            result.add(f"华盖{zhi}")
        return result
    
    def calc_tianguan_guiren(self, year_gan: str) -> Set[str]:
        """天官贵人"""
        result = set()
        tianguan_map = {
            "甲": "未", "乙": "申", "丙": "亥", "丁": "酉",
            "戊": "丑", "己": "戌", "庚": "午", "辛": "卯",
            "壬": "子", "癸": "巳"
        }
        zhi = tianguan_map.get(year_gan, "")
        if zhi:
            result.add(f"天官贵人{year_gan}{zhi}")
        return result
    
    def calc_fuxing_guiren(self, year_gan: str) -> Set[str]:
        """福星贵人"""
        result = set()
        fuxing_map = {
            "甲": "寅", "丙": "寅", "乙": "亥", "丁": "亥",
            "戊": "申", "己": "酉", "庚": "午", "辛": "未",
            "壬": "辰", "癸": "戌"
        }
        zhi = fuxing_map.get(year_gan, "")
        if zhi:
            result.add(f"福星贵人{year_gan}{zhi}")
        return result
    
    def calc_tianyin_guiren(self, year_gan: str) -> Set[str]:
        """天印贵人"""
        result = set()
        tianyin_map = {
            "甲": "寅", "乙": "亥", "丙": "未", "丁": "酉",
            "戊": "申", "己": "未", "庚": "午", "辛": "巳",
            "壬": "辰", "癸": "卯"
        }
        zhi = tianyin_map.get(year_gan, "")
        if zhi:
            result.add(f"天印贵人{year_gan}{zhi}")
        return result
    
    def calc_xuetang(self, year_gan: str) -> Set[str]:
        """学堂"""
        result = set()
        xuetang_map = {
            "甲": "亥", "乙": "亥",
            "丙": "申", "戊": "申",
            "丁": "酉", "己": "酉",
            "庚": "巳", "辛": "巳",
            "壬": "寅", "癸": "寅"
        }
        zhi = xuetang_map.get(year_gan, "")
        if zhi:
            result.add(f"学堂{year_gan}{zhi}")
        return result
    
    def calc_ciguan(self, year_gan: str) -> Set[str]:
        """词馆"""
        result = set()
        ciguan_map = {
            "甲": "寅", "乙": "寅",
            "丙": "亥", "戊": "亥",
            "丁": "申", "己": "申",
            "庚": "寅", "辛": "寅",
            "壬": "巳", "癸": "巳"
        }
        zhi = ciguan_map.get(year_gan, "")
        if zhi:
            result.add(f"词馆{year_gan}{zhi}")
        return result
    
    def calc_jinyu(self, year_zhi: str) -> Set[str]:
        """金舆"""
        result = set()
        jinyu_map = {
            "辰": "甲", "巳": "乙",
            "午": "丙", "未": "丁",
            "申": "庚", "酉": "辛",
            "戌": "壬", "亥": "癸",
            "子": "戊", "丑": "己"
        }
        gan = jinyu_map.get(year_zhi, "")
        if gan:
            result.add(f"金舆{gan}{year_zhi}")
        return result
    
    def calc_tianchu(self, day_gan: str) -> Set[str]:
        """天厨"""
        result = set()
        tianchu_map = {
            "甲": "巳", "丙": "巳",
            "丁": "午", "戊": "巳", "己": "午",
            "庚": "申", "辛": "酉",
            "壬": "亥", "癸": "子"
        }
        zhi = tianchu_map.get(day_gan, "")
        if zhi:
            result.add(f"天厨{day_gan}{zhi}")
        return result
    
    def calc_sanqi(self, gans: List[str]) -> Set[str]:
        """三奇贵人"""
        result = set()
        if "甲" in gans and "戊" in gans and "庚" in gans:
            result.add("天上三奇甲戊庚")
        if "乙" in gans and "丙" in gans and "丁" in gans:
            result.add("地下三奇乙丙丁")
        if "壬" in gans and "癸" in gans and "辛" in gans:
            result.add("人中三奇壬癸辛")
        return result
    
    def calc_taiji_guiren(self, year_gan: str) -> Set[str]:
        """太极贵人"""
        result = set()
        taiji_map = {
            "甲": ["子", "午"], "乙": ["子", "午"],
            "丙": ["卯", "酉"], "丁": ["卯", "酉"],
            "戊": ["辰", "戌", "丑", "未"],
            "己": ["辰", "戌", "丑", "未"],
            "庚": ["寅", "亥"], "辛": ["寅", "亥"],
            "壬": ["巳", "申"], "癸": ["巳", "申"]
        }
        zhis = taiji_map.get(year_gan, [])
        for zhi in zhis:
            result.add(f"太极贵人{year_gan}{zhi}")
        return result
    
    def calc_tianfu(self, year_gan: str) -> Set[str]:
        """天福"""
        result = set()
        tianfu_map = {
            "甲": "子", "庚": "午",
            "乙": "申", "辛": "巳",
            "丙": "寅", "戊": "寅",
            "壬": "申", "癸": "酉"
        }
        zhi = tianfu_map.get(year_gan, "")
        if zhi:
            result.add(f"天福{year_gan}{zhi}")
        return result
    
    def calc_hongluan(self, year_zhi: str) -> Set[str]:
        """红鸾"""
        result = set()
        hongluan_map = {
            "子": "卯", "丑": "寅", "寅": "丑", "卯": "子",
            "辰": "亥", "巳": "戌", "午": "酉", "未": "申",
            "申": "未", "酉": "午", "戌": "巳", "亥": "辰"
        }
        zhi = hongluan_map.get(year_zhi, "")
        if zhi:
            result.add(f"红鸾{zhi}")
        return result
    
    def calc_tianxi(self, year_zhi: str) -> Set[str]:
        """天喜"""
        result = set()
        hongluan_map = {
            "子": "卯", "丑": "寅", "寅": "丑", "卯": "子",
            "辰": "亥", "巳": "戌", "午": "酉", "未": "申",
            "申": "未", "酉": "午", "戌": "巳", "亥": "辰"
        }
        duichong = {
            "子": "午", "丑": "未", "寅": "申", "卯": "酉",
            "辰": "戌", "巳": "亥", "午": "子", "未": "丑",
            "申": "寅", "酉": "卯", "戌": "辰", "亥": "巳"
        }
        hl_zhi = hongluan_map.get(year_zhi, "")
        if hl_zhi:
            tx_zhi = duichong.get(hl_zhi, "")
            if tx_zhi:
                result.add(f"天喜{tx_zhi}")
        return result
    
    def calc_xianchi(self, zhi: str) -> Set[str]:
        """咸池桃花"""
        result = set()
        xianchi_map = {
            "申": "酉", "子": "酉", "辰": "酉",
            "寅": "卯", "午": "卯", "戌": "卯",
            "巳": "午", "酉": "午", "丑": "午",
            "亥": "子", "卯": "子", "未": "子"
        }
        z = xianchi_map.get(zhi, "")
        if z:
            result.add(f"咸池{z}")
        return result
    
    def calc_liuxia_sha(self, year_gan: str) -> Set[str]:
        """流霞煞"""
        result = set()
        liuxia_map = {
            "甲": "酉", "乙": "戌", "丙": "未", "丁": "申",
            "戊": "亥", "己": "子", "庚": "寅", "辛": "卯",
            "壬": "辰", "癸": "巳"
        }
        zhi = liuxia_map.get(year_gan, "")
        if zhi:
            result.add(f"流霞煞{zhi}")
        return result
    
    # ==================== 凶神计算 ====================
    
    def calc_jiesha(self, year_zhi: str) -> Set[str]:
        """劫煞"""
        result = set()
        jiesha_map = {
            "寅": "亥", "午": "亥", "戌": "亥",
            "申": "巳", "子": "巳", "辰": "巳",
            "亥": "申", "卯": "申", "未": "申",
            "巳": "寅", "酉": "寅", "丑": "寅"
        }
        zhi = jiesha_map.get(year_zhi, "")
        if zhi:
            result.add(f"劫煞{zhi}")
        return result
    
    def calc_wangshen(self, year_zhi: str) -> Set[str]:
        """亡神"""
        result = set()
        wangshen_map = {
            "寅": "巳", "午": "巳", "戌": "巳",
            "申": "亥", "子": "亥", "辰": "亥",
            "亥": "寅", "卯": "寅", "未": "寅",
            "巳": "申", "酉": "申", "丑": "申"
        }
        zhi = wangshen_map.get(year_zhi, "")
        if zhi:
            result.add(f"亡神{zhi}")
        return result
    
    def calc_sanxing(self, year_zhi: str) -> Set[str]:
        """三刑"""
        result = set()
        sanxing_map = {
            "寅": ["巳", "申"], "巳": ["寅", "申"], "申": ["寅", "巳"],
            "丑": ["未", "戌"], "未": ["丑", "戌"], "戌": ["丑", "未"],
            "子": ["卯"], "卯": ["子"],
            "辰": ["辰"], "午": ["午"], "酉": ["酉"], "亥": ["亥"]
        }
        zhis = sanxing_map.get(year_zhi, [])
        for zhi in zhis:
            result.add(f"三刑{year_zhi}{zhi}")
        return result
    
    def calc_liuha(self, year_zhi: str, day_zhi: str = "") -> Set[str]:
        """六害"""
        result = set()
        liuha_map = {
            "子": "未", "未": "子",
            "丑": "午", "午": "丑",
            "寅": "巳", "巳": "寅",
            "卯": "辰", "辰": "卯",
            "申": "亥", "亥": "申",
            "酉": "戌", "戌": "酉"
        }
        zhi = liuha_map.get(year_zhi, "")
        if zhi:
            result.add(f"六害{year_zhi}{zhi}")
        if day_zhi:
            zhi2 = liuha_map.get(day_zhi, "")
            if zhi2:
                result.add(f"六害{day_zhi}{zhi2}")
        return result
    
    def calc_yangren(self, gan: str) -> Set[str]:
        """阳刃"""
        result = set()
        yangren_map = {
            "甲": "卯", "乙": "寅",
            "丙": "午", "戊": "午",
            "丁": "巳", "己": "巳",
            "庚": "酉", "辛": "申",
            "壬": "子", "癸": "亥"
        }
        zhi = yangren_map.get(gan, "")
        if zhi:
            result.add(f"阳刃{gan}{zhi}")
        return result
    
    def calc_shiebai(self, day_ganzhi: str) -> Set[str]:
        """十恶大败"""
        result = set()
        shiebai_list = ["甲辰", "乙巳", "壬申", "丙申", "丁亥", "庚辰", 
                        "戊戌", "癸亥", "辛巳", "己丑"]
        if day_ganzhi in shiebai_list:
            result.add("十恶大败")
        return result
    
    def calc_kongwang(self, gans: List[str]) -> Set[str]:
        """空亡"""
        result = set()
        xun_map = {
            "甲": ["戌", "亥"], "甲戌": ["申", "酉"],
            "甲申": ["午", "未"], "甲午": ["辰", "巳"],
            "甲辰": ["寅", "卯"], "甲寅": ["子", "丑"]
        }
        for gan in gans:
            if gan in xun_map:
                for kw in xun_map[gan]:
                    result.add(f"空亡{kw}")
        return result
    
    def calc_zaisha(self, year_zhi: str) -> Set[str]:
        """灾煞"""
        result = set()
        zaisha_map = {
            "申": "午", "子": "午", "辰": "午",
            "亥": "酉", "卯": "酉", "未": "酉",
            "寅": "子", "午": "子", "戌": "子",
            "巳": "卯", "酉": "卯", "丑": "卯"
        }
        zhi = zaisha_map.get(year_zhi, "")
        if zhi:
            result.add(f"灾煞{zhi}")
        return result
    
    def calc_yuanchen(self, year_zhi: str) -> Set[str]:
        """元辰"""
        result = set()
        yuanchen_map = {
            "子": "未", "丑": "午", "寅": "巳", "卯": "辰",
            "辰": "卯", "巳": "寅", "午": "丑", "未": "子",
            "申": "亥", "酉": "戌", "戌": "酉", "亥": "申"
        }
        zhi = yuanchen_map.get(year_zhi, "")
        if zhi:
            result.add(f"元辰{zhi}")
        return result
    
    def calc_goujiao(self, year_zhi: str) -> Set[str]:
        """勾绞煞"""
        result = set()
        goujiao_map = {
            "子": "丑", "丑": "子",
            "寅": "卯", "卯": "寅",
            "辰": "巳", "巳": "辰",
            "午": "未", "未": "午",
            "申": "酉", "酉": "申",
            "戌": "亥", "亥": "戌"
        }
        zhi = goujiao_map.get(year_zhi, "")
        if zhi:
            result.add(f"勾绞煞{year_zhi}{zhi}")
        return result
    
    def calc_posuisha(self, year_zhi: str) -> Set[str]:
        """破碎煞"""
        result = set()
        posui_map = {
            "子": "巳", "午": "巳", "卯": "巳",
            "申": "酉", "酉": "酉", "寅": "酉", "亥": "酉",
            "辰": "丑", "戌": "丑", "丑": "丑"
        }
        zhi = posui_map.get(year_zhi, "")
        if zhi:
            result.add(f"破碎煞{zhi}")
        return result
    
    def calc_tianluo_diwang(self, year_zhi: str) -> Set[str]:
        """天罗地网"""
        result = set()
        if year_zhi in ["戌", "亥"]:
            result.add("天罗")
        if year_zhi in ["辰", "巳"]:
            result.add("地网")
        return result
    
    def calc_guchen(self, year_zhi: str) -> Set[str]:
        """孤辰"""
        result = set()
        guchen_map = {
            "寅": "巳", "卯": "巳", "辰": "巳",
            "巳": "申", "午": "申", "未": "申",
            "申": "亥", "酉": "亥", "戌": "亥",
            "亥": "寅", "子": "寅", "丑": "寅"
        }
        zhi = guchen_map.get(year_zhi, "")
        if zhi:
            result.add(f"孤辰{zhi}")
        return result
    
    def calc_guashu(self, year_zhi: str) -> Set[str]:
        """寡宿"""
        result = set()
        guashu_map = {
            "寅": "丑", "卯": "丑", "辰": "丑",
            "巳": "戌", "午": "戌", "未": "戌",
            "申": "未", "酉": "未", "戌": "未",
            "亥": "辰", "子": "辰", "丑": "辰"
        }
        zhi = guashu_map.get(year_zhi, "")
        if zhi:
            result.add(f"寡宿{zhi}")
        return result
    
    def calc_liue(self, year_zhi: str) -> Set[str]:
        """六厄"""
        result = set()
        liue_map = {
            "申": "卯", "子": "卯", "辰": "卯",
            "亥": "子", "卯": "子", "未": "子",
            "寅": "酉", "午": "酉", "戌": "酉",
            "巳": "午", "酉": "午", "丑": "午"
        }
        zhi = liue_map.get(year_zhi, "")
        if zhi:
            result.add(f"六厄{zhi}")
        return result
    
    def calc_baiyi_sha(self, year_zhi: str) -> Set[str]:
        """白衣杀"""
        result = set()
        baiyi_map = {
            "子": "卯", "午": "卯", "卯": "卯",
            "寅": "酉", "申": "酉", "亥": "酉",
            "辰": "丑", "戌": "丑", "丑": "丑"
        }
        zhi = baiyi_map.get(year_zhi, "")
        if zhi:
            result.add(f"白衣杀{zhi}")
        return result
    
    def calc_anjin_zsha(self, year_zhi: str) -> Set[str]:
        """暗金的煞"""
        result = set()
        anjin_map = {
            "巳": "酉", "酉": "酉", "丑": "酉",
            "申": "巳", "子": "巳", "辰": "巳",
            "寅": "丑", "午": "丑", "戌": "丑",
            "亥": "卯", "卯": "卯", "未": "卯"
        }
        zhi = anjin_map.get(year_zhi, "")
        if zhi:
            result.add(f"暗金煞{zhi}")
        return result
    
    def calc_pingtou_daoge(self, day_gan: str, zhi_list: List[str]) -> Set[str]:
        """平头倒戈"""
        result = set()
        if day_gan in ["甲", "丙", "戊", "庚", "壬"]:
            for zhi in zhi_list:
                if zhi in ["辰", "戌", "丑", "未"]:
                    result.add(f"平头{day_gan}{zhi}")
        if day_gan in ["乙", "丁", "己", "辛", "癸"]:
            for zhi in zhi_list:
                if zhi in ["辰", "戌", "丑", "未"]:
                    result.add(f"倒戈{day_gan}{zhi}")
        return result
    
    def calc_zhenjing(self, day_zhi: str, hour_zhi: str) -> Set[str]:
        """悬针"""
        result = set()
        duichong = {
            "子": "午", "午": "子",
            "丑": "未", "未": "丑",
            "寅": "申", "申": "寅",
            "卯": "酉", "酉": "卯",
            "辰": "戌", "戌": "辰",
            "巳": "亥", "亥": "巳"
        }
        for dz in [day_zhi, hour_zhi]:
            target = duichong.get(dz, "")
            if target:
                result.add(f"悬针{dz}{target}")
        return result
    
    def calc_pozi(self, year_zhi: str, hour_zhi: str) -> Set[str]:
        """破字"""
        result = set()
        xing_map = {
            "子": ["卯", "辰"], "丑": ["戌", "未"],
            "寅": ["巳", "申"], "卯": ["子", "辰"],
            "辰": ["酉", "戌"], "巳": ["寅", "亥"],
            "午": ["午", "未"], "未": ["丑", "辰"],
            "申": ["寅", "巳"], "酉": ["卯", "戌"],
            "戌": ["辰", "丑"], "亥": ["申", "寅"]
        }
        xing_list = xing_map.get(year_zhi, [])
        if hour_zhi in xing_list:
            result.add(f"破字{hour_zhi}")
        return result
    
    def calc_hongyan_sha(self, day_gan: str) -> Set[str]:
        """红艳煞"""
        result = set()
        hongyan_map = {
            "甲": "午", "乙": "申", "丙": "寅", "丁": "未",
            "戊": "辰", "己": "戌", "庚": "戌", "辛": "酉",
            "壬": "子", "癸": "亥"
        }
        zhi = hongyan_map.get(day_gan, "")
        if zhi:
            result.add(f"红艳煞{zhi}")
        return result
    
    # ==================== 主计算函数 ====================
    
    def calculate(self, year_ganzhi: str, month_ganzhi: str, 
                  day_ganzhi: str, hour_ganzhi: str,
                  year_nayin: str = "",
                  dayun_ganzhi: str = "",
                  liunian_ganzhi: str = "") -> Dict[str, Any]:
        """
        计算所有神煞
        
        参数:
            year_ganzhi: 年柱干支
            month_ganzhi: 月柱干支
            day_ganzhi: 日柱干支
            hour_ganzhi: 时柱干支
            year_nayin: 年柱纳音
            dayun_ganzhi: 大运干支（可选）
            liunian_ganzhi: 流年干支（可选）
        """
        if not year_nayin:
            year_nayin = self._get_nayin(year_ganzhi)
        
        year_gan = year_ganzhi[0] if year_ganzhi else ""
        year_zhi = year_ganzhi[1] if year_ganzhi and len(year_ganzhi) > 1 else ""
        month_gan = month_ganzhi[0] if month_ganzhi else ""
        month_zhi = month_ganzhi[1] if month_ganzhi and len(month_ganzhi) > 1 else ""
        day_gan = day_ganzhi[0] if day_ganzhi else ""
        day_zhi = day_ganzhi[1] if day_ganzhi and len(day_ganzhi) > 1 else ""
        hour_gan = hour_ganzhi[0] if hour_ganzhi else ""
        hour_zhi = hour_ganzhi[1] if hour_ganzhi and len(hour_ganzhi) > 1 else ""
        
        dayun_gan = dayun_ganzhi[0] if dayun_ganzhi else ""
        dayun_zhi = dayun_ganzhi[1] if dayun_ganzhi and len(dayun_ganzhi) > 1 else ""
        
        liunian_gan = liunian_ganzhi[0] if liunian_ganzhi else ""
        liunian_zhi = liunian_ganzhi[1] if liunian_ganzhi and len(liunian_ganzhi) > 1 else ""
        
        gans = [year_gan, month_gan, day_gan, hour_gan]
        zhi_list = [year_zhi, month_zhi, day_zhi, hour_zhi]
        
        result = {
            "input": {
                "year_ganzhi": year_ganzhi,
                "month_ganzhi": month_ganzhi,
                "day_ganzhi": day_ganzhi,
                "hour_ganzhi": hour_ganzhi,
                "year_nayin": year_nayin,
                "dayun_ganzhi": dayun_ganzhi,
                "liunian_ganzhi": liunian_ganzhi
            },
            "year": {"jishen": set(), "xiongshen": set()},
            "month": {"jishen": set(), "xiongshen": set()},
            "day": {"jishen": set(), "xiongshen": set()},
            "hour": {"jishen": set(), "xiongshen": set()},
            "dayun": {"jishen": set(), "xiongshen": set()},
            "liunian": {"jishen": set(), "xiongshen": set()}
        }
        
        # ===== 年柱神煞 =====
        yj = result["year"]["jishen"]
        yx = result["year"]["xiongshen"]
        
        yj.update(self.calc_tianyi_guiren(year_gan))
        yj.update(self.calc_tiande(month_zhi))
        yj.update(self.calc_yuede(month_zhi))
        yj.update(self.calc_lushen(year_gan))
        yj.update(self.calc_yima(year_zhi))
        yj.update(self.calc_wenxing(year_gan))
        yj.update(self.calc_huagai(year_zhi))
        yj.update(self.calc_tianguan_guiren(year_gan))
        yj.update(self.calc_fuxing_guiren(year_gan))
        yj.update(self.calc_tianyin_guiren(year_gan))
        yj.update(self.calc_xuetang(year_gan))
        yj.update(self.calc_ciguan(year_gan))
        yj.update(self.calc_jinyu(year_zhi))
        yj.update(self.calc_sanqi(gans))
        yj.update(self.calc_taiji_guiren(year_gan))
        yj.update(self.calc_tianfu(year_gan))
        yj.update(self.calc_hongluan(year_zhi))
        yj.update(self.calc_tianxi(year_zhi))
        yj.update(self.calc_xianchi(year_zhi))
        yj.update(self.calc_liuxia_sha(year_gan))
        
        yx.update(self.calc_jiesha(year_zhi))
        yx.update(self.calc_wangshen(year_zhi))
        yx.update(self.calc_sanxing(year_zhi))
        yx.update(self.calc_liuha(year_zhi, day_zhi))
        yx.update(self.calc_yangren(year_gan))
        yx.update(self.calc_kongwang(gans))
        yx.update(self.calc_zaisha(year_zhi))
        yx.update(self.calc_yuanchen(year_zhi))
        yx.update(self.calc_goujiao(year_zhi))
        yx.update(self.calc_posuisha(year_zhi))
        yx.update(self.calc_tianluo_diwang(year_zhi))
        yx.update(self.calc_guchen(year_zhi))
        yx.update(self.calc_guashu(year_zhi))
        yx.update(self.calc_liue(year_zhi))
        yx.update(self.calc_baiyi_sha(year_zhi))
        yx.update(self.calc_anjin_zsha(year_zhi))
        
        # ===== 月柱神煞 =====
        mj = result["month"]["jishen"]
        mx = result["month"]["xiongshen"]
        
        mj.update(self.calc_tiande(month_zhi))
        mj.update(self.calc_yuede(month_zhi))
        
        # ===== 日柱神煞 =====
        dj = result["day"]["jishen"]
        dx = result["day"]["xiongshen"]
        
        dj.update(self.calc_tianyi_guiren(day_gan))
        dj.update(self.calc_lushen(day_gan))
        dj.update(self.calc_wenchang(day_gan))
        dj.update(self.calc_tianchu(day_gan))
        dj.update(self.calc_sanqi(gans))
        
        dx.update(self.calc_yangren(day_gan))
        dx.update(self.calc_shiebai(day_ganzhi))
        dx.update(self.calc_pingtou_daoge(day_gan, zhi_list))
        dx.update(self.calc_zhenjing(day_zhi, hour_zhi))
        dx.update(self.calc_hongyan_sha(day_gan))
        dx.update(self.calc_liuha(year_zhi, day_zhi))
        
        # ===== 时柱神煞 =====
        hj = result["hour"]["jishen"]
        hx = result["hour"]["xiongshen"]
        
        hj.update(self.calc_lushen(hour_gan))
        hx.update(self.calc_yangren(hour_gan))
        hx.update(self.calc_zhenjing(day_zhi, hour_zhi))
        hx.update(self.calc_pozi(year_zhi, hour_zhi))
        
        # ===== 大运神煞 =====
        if dayun_ganzhi:
            daj = result["dayun"]["jishen"]
            dax = result["dayun"]["xiongshen"]
            
            daj.update(self.calc_yima(dayun_zhi))
            daj.update(self.calc_lushen(dayun_gan))
            daj.update(self.calc_xianchi(dayun_zhi))
            daj.update(self.calc_hongluan(dayun_zhi))
            daj.update(self.calc_tianxi(dayun_zhi))
            
            dax.update(self.calc_jiesha(dayun_zhi))
            dax.update(self.calc_wangshen(dayun_zhi))
            dax.update(self.calc_yangren(dayun_gan))
        
        # ===== 流年神煞 =====
        if liunian_ganzhi:
            lij = result["liunian"]["jishen"]
            lix = result["liunian"]["xiongshen"]
            
            lij.update(self.calc_yima(liunian_zhi))
            lij.update(self.calc_lushen(liunian_gan))
            lij.update(self.calc_xianchi(liunian_zhi))
            lij.update(self.calc_hongluan(liunian_zhi))
            lij.update(self.calc_tianxi(liunian_zhi))
            lij.update(self.calc_tianyi_guiren(liunian_gan))
            lij.update(self.calc_liuxia_sha(liunian_gan))
            
            lix.update(self.calc_jiesha(liunian_zhi))
            lix.update(self.calc_wangshen(liunian_zhi))
            lix.update(self.calc_yangren(liunian_gan))
            lix.update(self.calc_sanxing(liunian_zhi))
            lix.update(self.calc_kongwang([liunian_gan]))
            lix.update(self.calc_zaisha(liunian_zhi))
            lix.update(self.calc_yuanchen(liunian_zhi))
            lix.update(self.calc_hongyan_sha(liunian_gan))
        
        # 转换set为list便于JSON序列化
        for col in ["year", "month", "day", "hour", "dayun", "liunian"]:
            result[col]["jishen"] = list(result[col]["jishen"])
            result[col]["xiongshen"] = list(result[col]["xiongshen"])
        
        return result


def calculate_shensha(year_ganzhi: str, month_ganzhi: str, 
                      day_ganzhi: str, hour_ganzhi: str,
                      year_nayin: str = "",
                      dayun_ganzhi: str = "",
                      liunian_ganzhi: str = "") -> Dict[str, Any]:
    """
    便捷函数：计算神煞
    
    用法示例：
    # 只算四柱
    result = calculate_shensha("甲子", "丙寅", "戊辰", "壬申")
    
    # 带大运流年
    result = calculate_shensha("甲子", "丙寅", "戊辰", "壬申", "", "乙丑", "丙午")
    """
    calc = ShenShaCalculator()
    return calc.calculate(year_ganzhi, month_ganzhi, day_ganzhi, hour_ganzhi, 
                         year_nayin, dayun_ganzhi, liunian_ganzhi)


def print_shensha(result: Dict[str, Any]):
    """格式化打印神煞结果"""
    print("=" * 60)
    print("【神煞排列结果】")
    print("=" * 60)
    
    inp = result["input"]
    print(f"四柱: {inp['year_ganzhi']} {inp['month_ganzhi']} {inp['day_ganzhi']} {inp['hour_ganzhi']}")
    print(f"年纳音: {inp['year_nayin']}")
    if inp.get('dayun_ganzhi'):
        print(f"大运: {inp['dayun_ganzhi']}")
    if inp.get('liunian_ganzhi'):
        print(f"流年: {inp['liunian_ganzhi']}")
    print()
    
    for col, col_name in [("year", "年柱"), ("month", "月柱"), ("day", "日柱"), 
                          ("hour", "时柱"), ("dayun", "大运"), ("liunian", "流年")]:
        data = result.get(col, {})
        if data.get("jishen") or data.get("xiongshen"):
            print(f"\n【{col_name}】")
            if data.get("jishen"):
                print(f"  吉神: {', '.join(data['jishen'])}")
            if data.get("xiongshen"):
                print(f"  凶神: {', '.join(data['xiongshen'])}")


if __name__ == "__main__":
    print("=" * 60)
    print("=== 测试1: 四柱神煞 ===")
    print("=" * 60)
    result = calculate_shensha("甲子", "丙寅", "戊辰", "壬申", "海中金")
    print_shensha(result)
    
    print("\n" + "=" * 60)
    print("=== 测试2: 带大运流年 ===")
    print("=" * 60)
    result = calculate_shensha("甲子", "丙寅", "戊辰", "壬申", "海中金", "乙丑", "丙午")
    print_shensha(result)
