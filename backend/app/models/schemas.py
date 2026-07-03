from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class DiagnosisRequest(BaseModel):
    """诊断请求"""
    region_id: Optional[str] = None  # 地区ID


class DiagnosisResult(BaseModel):
    """单条识别结果"""
    disease_name: str          # 病害英文名
    disease_name_cn: str       # 病害中文名
    confidence: float          # 置信度 0-1
    crop_name: str             # 作物名称


class TreatmentPlan(BaseModel):
    """防治方案"""
    disease_name_cn: str
    crop_name: str
    pathogen: str              # 病原
    symptoms: str              # 症状描述
    occurrence: str            # 发生规律
    agricultural_control: str  # 农业防治
    biological_control: str    # 生物防治
    chemical_control: str      # 化学防治（农药）
    recommended_pesticides: list[str]  # 推荐农药列表
    prevention_tips: str       # 预防提示


class LocalPolicy(BaseModel):
    """本地化政策"""
    region_name: str
    policy_title: str
    policy_content: str
    recommended_pesticides: list[str]
    source: str


class DiagnosisResponse(BaseModel):
    """完整诊断响应"""
    success: bool
    top_prediction: DiagnosisResult
    top3_predictions: list[DiagnosisResult]
    treatment_plan: Optional[TreatmentPlan] = None
    local_policies: Optional[LocalPolicy] = None
    message: str = ""


class RegionInfo(BaseModel):
    """地区信息"""
    id: str
    name: str
    level: str  # province / city / county
    parent_id: Optional[str] = None


class KnowledgeItem(BaseModel):
    """知识库条目"""
    id: int
    disease_name_cn: str
    disease_name_en: str
    crop_name: str
    pathogen: str
    symptoms: str
    treatment: str
    image_url: str
