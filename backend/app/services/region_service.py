import logging

logger = logging.getLogger(__name__)

# 地区数据（省-市-县三级），演示数据 + 部分真实政策摘要
# 实际部署可扩展为数据库 + 爬虫动态更新

REGION_POLICIES = {
    "henan": {
        "name": "河南省",
        "policies": {
            "title": "河南省农作物病虫害绿色防控技术方案（2024年）",
            "content": (
                "河南省农业农村厅发布：全省推行'一县一策'病虫害防控方案，"
                "重点推广小麦赤霉病、玉米草地贪夜蛾、水稻稻瘟病等重大病虫害绿色防控技术。"
                "要求各县建立病虫监测点，及时发布预警信息，指导农户科学用药。"
            ),
            "recommended_pesticides": [
                "戊唑醇悬浮剂（小麦赤霉病）",
                "氯虫苯甲酰胺（草地贪夜蛾）",
                "吡虫啉（蚜虫）",
                "高效氯氟氰菊酯（多种害虫）"
            ],
            "source": "河南省农业农村厅官网"
        }
    },
    "shandong": {
        "name": "山东省",
        "policies": {
            "title": "山东省到2025年化学农药减量化行动方案",
            "content": (
                "山东省农业农村厅：推进绿色防控与统防统治融合，"
                "重点建设100个省级病虫害绿色防控示范区。"
                "推广生物农药替代化学农药，对使用生物农药的农户给予补贴。"
                "蔬菜主产区重点防治番茄黄化曲叶病毒病、辣椒疫病等。"
            ),
            "recommended_pesticides": [
                "枯草芽孢杆菌（生物制剂）",
                "Bt制剂（鳞翅目害虫）",
                "啶虫脒（蚜虫、粉虱）",
                "嘧菌酯（广谱杀菌）"
            ],
            "source": "山东省农业农村厅官网"
        }
    },
    "heilongjiang": {
        "name": "黑龙江省",
        "policies": {
            "title": "黑龙江省大豆玉米病虫害防控技术指导意见",
            "content": (
                "黑龙江省植检植保站：针对大豆根腐病、玉米大斑病、"
                "马铃薯晚疫病等主要病虫害，制定分区防控方案。"
                "重点推广种子包衣、生物防控、精准施药等技术。"
                "建立全省病虫监测网络，实现数字化预警。"
            ),
            "recommended_pesticides": [
                "吡唑醚菌酯（大豆根腐病）",
                "苯醚甲环唑（玉米大斑病）",
                "霜脲·锰锌（马铃薯晚疫病）",
                "赤眼蜂（生物防治玉米螟）"
            ],
            "source": "黑龙江省植检植保站"
        }
    },
    "sichuan": {
        "name": "四川省",
        "policies": {
            "title": "四川省水稻病虫绿色防控技术方案",
            "content": (
                "四川省农业农村厅：全省水稻病虫害防控以稻瘟病、稻飞虱、"
                "稻纵卷叶螟为重点。推广稻鸭共育、性诱剂诱杀、"
                "生物农药等绿色防控技术。在成都平原、川中丘陵、"
                "川南等水稻主产区建设绿色防控示范基地。"
            ),
            "recommended_pesticides": [
                "春雷霉素（稻瘟病）",
                "井冈霉素（纹枯病）",
                "阿维菌素（稻纵卷叶螟）",
                "吡蚜酮（稻飞虱）"
            ],
            "source": "四川省农业农村厅官网"
        }
    },
    "guangdong": {
        "name": "广东省",
        "policies": {
            "title": "广东省农作物病虫害防治条例实施办法",
            "content": (
                "广东省农业农村厅：针对岭南特色经济作物——荔枝、龙眼、"
                "柑橘等病虫害开展专项防控。重点防治柑橘黄龙病、"
                "荔枝蒂蛀虫。要求全省农药经营门店建立电子台账，"
                "实现农药可追溯管理。推广植保无人机统防统治。"
            ),
            "recommended_pesticides": [
                "矿物油乳剂（柑橘木虱/黄龙病媒介）",
                "高效氯氰菊酯（荔枝蒂蛀虫）",
                "咪鲜胺（炭疽病）",
                "阿维·啶虫脒（复合杀虫）"
            ],
            "source": "广东省农业农村厅官网"
        }
    },
}

# 省下面的市县列表（演示用）
REGION_TREE = [
    {
        "id": "henan",
        "name": "河南省",
        "level": "province",
        "parent_id": None,
        "children": [
            {"id": "henan_zz", "name": "郑州市", "level": "city", "parent_id": "henan"},
            {"id": "henan_ly", "name": "洛阳市", "level": "city", "parent_id": "henan"},
            {"id": "henan_kf", "name": "开封市", "level": "city", "parent_id": "henan"},
            {"id": "henan_ny", "name": "南阳市", "level": "city", "parent_id": "henan"},
            {"id": "henan_zk", "name": "周口市", "level": "city", "parent_id": "henan"},
            {"id": "henan_xc", "name": "许昌市", "level": "city", "parent_id": "henan"},
        ]
    },
    {
        "id": "shandong",
        "name": "山东省",
        "level": "province",
        "parent_id": None,
        "children": [
            {"id": "sd_jn", "name": "济南市", "level": "city", "parent_id": "shandong"},
            {"id": "sd_qd", "name": "青岛市", "level": "city", "parent_id": "shandong"},
            {"id": "sd_wf", "name": "潍坊市", "level": "city", "parent_id": "shandong"},
            {"id": "sd_yt", "name": "烟台市", "level": "city", "parent_id": "shandong"},
            {"id": "sd_jn_", "name": "济宁市", "level": "city", "parent_id": "shandong"},
        ]
    },
    {
        "id": "heilongjiang",
        "name": "黑龙江省",
        "level": "province",
        "parent_id": None,
        "children": [
            {"id": "hlj_hb", "name": "哈尔滨市", "level": "city", "parent_id": "heilongjiang"},
            {"id": "hlj_dq", "name": "大庆市", "level": "city", "parent_id": "heilongjiang"},
            {"id": "hlj_qqhr", "name": "齐齐哈尔市", "level": "city", "parent_id": "heilongjiang"},
            {"id": "hlj_jms", "name": "佳木斯市", "level": "city", "parent_id": "heilongjiang"},
        ]
    },
    {
        "id": "sichuan",
        "name": "四川省",
        "level": "province",
        "parent_id": None,
        "children": [
            {"id": "sc_cd", "name": "成都市", "level": "city", "parent_id": "sichuan"},
            {"id": "sc_my", "name": "绵阳市", "level": "city", "parent_id": "sichuan"},
            {"id": "sc_dy", "name": "德阳市", "level": "city", "parent_id": "sichuan"},
            {"id": "sc_nc", "name": "南充市", "level": "city", "parent_id": "sichuan"},
        ]
    },
    {
        "id": "guangdong",
        "name": "广东省",
        "level": "province",
        "parent_id": None,
        "children": [
            {"id": "gd_gz", "name": "广州市", "level": "city", "parent_id": "guangdong"},
            {"id": "gd_sz", "name": "深圳市", "level": "city", "parent_id": "guangdong"},
            {"id": "gd_mm", "name": "茂名市", "level": "city", "parent_id": "guangdong"},
            {"id": "gd_zj", "name": "湛江市", "level": "city", "parent_id": "guangdong"},
        ]
    },
]


def get_region_tree() -> list:
    """获取完整地区树"""
    return REGION_TREE


def get_policy(region_id: str) -> dict | None:
    """根据地区ID获取政策信息"""
    # 从市ID中提取省ID
    province_id = region_id.split("_")[0] if "_" in region_id else region_id
    province = REGION_POLICIES.get(province_id)
    if not province:
        return None
    # 找到城市名
    city_name = None
    for p in REGION_TREE:
        if p["id"] == province_id:
            for c in p.get("children", []):
                if c["id"] == region_id:
                    city_name = c["name"]
                    break
            break
    return {
        "region_name": city_name or province["name"],
        "policy_title": province["policies"]["title"],
        "policy_content": province["policies"]["content"],
        "recommended_pesticides": province["policies"]["recommended_pesticides"],
        "source": province["policies"]["source"],
    }
