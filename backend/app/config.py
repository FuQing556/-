import os
from pathlib import Path

# 项目根目录
BASE_DIR = Path(__file__).resolve().parent.parent

# 模型配置
MODEL_NAME = str(BASE_DIR / "models" / "wambugu71--crop_leaf_diseases_vit")
MODEL_CACHE_DIR = BASE_DIR / "models" / "cache"
LOCAL_MODEL_PATH = BASE_DIR / "models" / "wambugu71--crop_leaf_diseases_vit"

# 数据库
DATABASE_URL = f"sqlite:///{BASE_DIR / 'data' / 'app.db'}"

# 上传文件
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
MAX_UPLOAD_SIZE = 10 * 1024 * 1024  # 10MB

# 服务配置
HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "8000"))
