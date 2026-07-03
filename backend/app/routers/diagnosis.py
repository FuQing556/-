import logging
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from app.models.schemas import DiagnosisResponse, DiagnosisResult
from app.services.inference import predict, is_healthy
from app.services.recommendation import get_treatment_plan, generate_fallback_plan
from app.services.region_service import get_policy
from app.config import UPLOAD_DIR, MAX_UPLOAD_SIZE
import uuid
import os

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/api", tags=["diagnosis"])


@router.post("/diagnose", response_model=DiagnosisResponse)
async def diagnose(
    image: UploadFile = File(...),
    region_id: str = Form(default=""),
):
    """上传病虫害图片进行诊断"""
    # 验证文件类型
    if image.content_type not in ("image/jpeg", "image/png", "image/jpg", "image/webp"):
        raise HTTPException(400, "仅支持 JPG/PNG/WEBP 格式的图片")

    # 保存上传文件
    ext = os.path.splitext(image.filename or "upload.jpg")[1] or ".jpg"
    filename = f"{uuid.uuid4().hex}{ext}"
    filepath = UPLOAD_DIR / filename

    content = await image.read()
    if len(content) > MAX_UPLOAD_SIZE:
        raise HTTPException(400, "图片大小不能超过 10MB")

    with open(filepath, "wb") as f:
        f.write(content)

    # 推理
    try:
        predictions = predict(str(filepath))
    except Exception as e:
        logger.error(f"Inference failed: {e}")
        raise HTTPException(500, f"AI 识别失败: {str(e)}")

    if not predictions:
        raise HTTPException(500, "未能识别出任何结果，请尝试更清晰的图片")

    top = predictions[0]
    top_result = DiagnosisResult(**top)

    top3 = [DiagnosisResult(**p) for p in predictions]

    # 如果是健康植株
    if is_healthy(top):
        return DiagnosisResponse(
            success=True,
            top_prediction=top_result,
            top3_predictions=top3,
            message=f"该{top['crop_name']}植株健康，未检测到明显病害。请继续保持良好的田间管理！"
        )

    # 获取防治方案
    plan = get_treatment_plan(top["disease_name"])
    if not plan:
        plan = generate_fallback_plan(top["disease_name_cn"], top["crop_name"])

    # 获取本地化政策
    local_policy = None
    if region_id:
        local_policy = get_policy(region_id)

    return DiagnosisResponse(
        success=True,
        top_prediction=top_result,
        top3_predictions=top3,
        treatment_plan=plan,
        local_policies=local_policy,
        message=f"检测到 {top['crop_name']} {top['disease_name_cn']}（置信度 {top['confidence']:.0%}）"
    )
