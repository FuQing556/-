from fastapi import APIRouter, HTTPException
from app.services.region_service import get_region_tree, get_policy

router = APIRouter(prefix="/api", tags=["region"])


@router.get("/regions")
async def list_regions():
    """获取地区层级树"""
    return {"regions": get_region_tree()}


@router.get("/regions/{region_id}/policy")
async def get_region_policy(region_id: str):
    """获取指定地区的政策信息"""
    policy = get_policy(region_id)
    if not policy:
        raise HTTPException(404, f"未找到该地区的政策信息: {region_id}")
    return policy
