import json
import logging
from pathlib import Path
from app.services.inference import DISEASE_CN_MAP, is_healthy

logger = logging.getLogger(__name__)

# 加载知识库
_KB_PATH = Path(__file__).resolve().parent.parent / "data" / "knowledge_base.json"
_knowledge_base = None


def _load_kb():
    global _knowledge_base
    if _knowledge_base is None:
        try:
            with open(_KB_PATH, "r", encoding="utf-8") as f:
                _knowledge_base = json.load(f)
        except FileNotFoundError:
            logger.warning(f"Knowledge base not found at {_KB_PATH}")
            _knowledge_base = {}
    return _knowledge_base


def get_treatment_plan(disease_name_en: str) -> dict | None:
    """根据病害英文名获取防治方案"""
    kb = _load_kb()
    # 尝试精确匹配
    plan = kb.get(disease_name_en)
    if plan:
        return plan
    # 尝试模糊匹配
    for key in kb:
        if disease_name_en.lower() in key.lower() or key.lower() in disease_name_en.lower():
            return kb[key]
    return None


def generate_fallback_plan(disease_name_cn: str, crop_name: str) -> dict:
    """当知识库中没有该病害时，生成通用防治方案"""
    return {
        "disease_name_cn": disease_name_cn,
        "crop_name": crop_name,
        "pathogen": f"请咨询当地农业技术人员确认病原",
        "symptoms": f"{crop_name}{disease_name_cn}的典型症状，建议参考当地植保站发布的病虫害图谱",
        "occurrence": "请关注当地农业部门发布的病虫害预警信息",
        "agricultural_control": (
            "1. 选用抗病品种；"
            "2. 合理轮作倒茬，避免连作；"
            "3. 及时清除病残体，减少侵染源；"
            "4. 加强田间管理，合理施肥灌溉"
        ),
        "biological_control": (
            "1. 可选用枯草芽孢杆菌、木霉菌等生物制剂；"
            "2. 保护和利用天敌昆虫；"
            "3. 使用植物源农药如苦参碱、印楝素等"
        ),
        "chemical_control": (
            "1. 发病初期及时喷药防治；"
            "2. 注意轮换用药，避免产生抗药性；"
            "3. 严格遵守农药安全间隔期"
        ),
        "recommended_pesticides": [
            "请根据当地农药供应目录选择登记药剂",
            "建议咨询当地农技人员确定具体用药方案"
        ],
        "prevention_tips": (
            "1. 定期巡查田间，做到早发现、早防治；"
            "2. 关注气象预报，雨前雨后重点防治；"
            "3. 建立田间档案，记录病虫害发生与防治情况"
        ),
    }
