import logging
from pathlib import Path
from typing import Optional
from PIL import Image
from app.config import MODEL_NAME, MODEL_CACHE_DIR, LOCAL_MODEL_PATH

logger = logging.getLogger(__name__)

# 延迟加载模型，避免启动时卡住
_classifier = None
_model_loaded = False

# 病害英文名 → 中文名映射（匹配实际模型 13 类）
DISEASE_CN_MAP = {
    "Corn___Common_Rust": ("玉米锈病", "玉米"),
    "Corn___Gray_Leaf_Spot": ("玉米灰斑病", "玉米"),
    "Corn___Healthy": ("玉米（健康）", "玉米"),
    "Invalid": ("无法识别", "未知"),
    "Potato___Early_Blight": ("马铃薯早疫病", "马铃薯"),
    "Potato___Healthy": ("马铃薯（健康）", "马铃薯"),
    "Potato___Late_Blight": ("马铃薯晚疫病", "马铃薯"),
    "Rice___Brown_Spot": ("水稻胡麻斑病", "水稻"),
    "Rice___Healthy": ("水稻（健康）", "水稻"),
    "Rice___Leaf_Blast": ("水稻稻瘟病", "水稻"),
    "Wheat___Brown_Rust": ("小麦叶锈病", "小麦"),
    "Wheat___Healthy": ("小麦（健康）", "小麦"),
    "Wheat___Yellow_Rust": ("小麦条锈病", "小麦"),
}


def get_classifier():
    """获取或初始化分类器（延迟加载）"""
    global _classifier, _model_loaded
    if not _model_loaded:
        logger.info(f"Loading model: {MODEL_NAME} ...")
        try:
            from transformers import pipeline
            # 优先使用本地模型
            model_path = str(LOCAL_MODEL_PATH) if LOCAL_MODEL_PATH.exists() else MODEL_NAME
            logger.info(f"Using model: {model_path}")
            _classifier = pipeline(
                "image-classification",
                model=model_path,
            )
            _model_loaded = True
            logger.info("Model loaded successfully!")
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            raise
    return _classifier


def predict(image_path: str) -> list[dict]:
    """对图片进行推理，返回 Top-3 预测"""
    classifier = get_classifier()
    image = Image.open(image_path).convert("RGB")
    results = classifier(image, top_k=3)

    enriched = []
    for r in results:
        label = r["label"]
        cn_name, crop = DISEASE_CN_MAP.get(label, (label, "未知"))
        enriched.append({
            "disease_name": label,
            "disease_name_cn": cn_name,
            "confidence": round(r["score"], 4),
            "crop_name": crop,
        })
    return enriched


def is_healthy(prediction: dict) -> bool:
    """判断预测结果是否为健康"""
    return "healthy" in prediction["disease_name"].lower()
