from fastapi import APIRouter, HTTPException
from app.services.recommendation import _load_kb

router = APIRouter(prefix="/api", tags=["knowledge"])


@router.get("/knowledge")
async def list_knowledge(crop: str = "", search: str = ""):
    """获取知识库列表，可按作物名称筛选或搜索"""
    kb = _load_kb()
    items = []
    for key, val in kb.items():
        if crop and val.get("crop_name", "") != crop:
            continue
        if search:
            cn = val.get("disease_name_cn", "")
            en = val.get("disease_name_en", key)
            if search not in cn and search.lower() not in en.lower():
                continue
        items.append({
            "disease_name_en": key,
            "disease_name_cn": val.get("disease_name_cn", ""),
            "crop_name": val.get("crop_name", ""),
            "pathogen": val.get("pathogen", ""),
            "symptoms": val.get("symptoms", ""),
        })
    return {"total": len(items), "items": items}


@router.get("/knowledge/{disease_name}")
async def get_knowledge_detail(disease_name: str):
    """获取某个病害的详细信息"""
    kb = _load_kb()
    # URL decode and match
    from urllib.parse import unquote
    name = unquote(disease_name)
    plan = kb.get(name)
    if not plan:
        for key in kb:
            if name.lower() in key.lower() or key.lower() in name.lower():
                plan = kb[key]
                break
    if not plan:
        raise HTTPException(404, f"未找到病害信息: {name}")
    return plan


@router.get("/crops")
async def list_crops():
    """获取支持的作物列表"""
    kb = _load_kb()
    crops = sorted(set(v.get("crop_name", "") for v in kb.values() if v.get("crop_name")))
    return {"crops": crops}
