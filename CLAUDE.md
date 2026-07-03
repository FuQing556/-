# CLAUDE.md

## 项目概述

AI农作物病虫害"手机问诊"系统——基于 ViT 图像识别的农作物病虫害诊断 Web 应用。农户用手机拍照/选照片，AI 即时识别病害类型并给出本地化综合防治方案。

- **后端**: Python FastAPI + PyTorch + Transformers (ViT)
- **前端**: React 18 + Vite + TailwindCSS（移动端响应式）
- **部署**: Docker → Railway

## 常用命令

```bash
# 后端开发
cd backend
pip install -r requirements.txt
python run.py                              # 启动后端 :8000

# 前端开发
cd frontend
npm install
npx vite --host 0.0.0.0 --port 5173       # 启动前端 :5173（开发模式，API 代理到 :8000）

# 生产构建
cd frontend && npx vite build              # 构建前端静态文件到 dist/
cd backend && python run.py                # 启动后端（自动托管前端 dist/）

# Docker
docker build -t crop-diagnosis .
docker run -p 8000:8000 crop-diagnosis
```

## 项目结构

```
buxixi/
├── backend/
│   ├── app/
│   │   ├── main.py                   # FastAPI 入口，生产模式托管前端
│   │   ├── config.py                 # 模型路径、上传目录等配置
│   │   ├── routers/
│   │   │   ├── diagnosis.py          # POST /api/diagnose（图片+地区→诊断）
│   │   │   ├── knowledge.py          # GET /api/knowledge（知识库）
│   │   │   └── region.py             # GET /api/regions（地区政策）
│   │   ├── services/
│   │   │   ├── inference.py          # ViT 模型加载+推理，DISEASE_CN_MAP 中文映射
│   │   │   ├── recommendation.py     # 防治方案匹配（知识库查询+fallback）
│   │   │   └── region_service.py     # 5 省本地化政策数据
│   │   ├── models/schemas.py         # Pydantic 请求/响应模型
│   │   └── data/knowledge_base.json  # 9 种病害的中文知识库（JSON）
│   ├── models/                       # 预训练模型缓存（gitignore）
│   ├── scripts/download_model_urllib.py  # 用 urllib 下载模型（绕过 SSL 问题）
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── Home.jsx              # 首页：地区选择 + 相册/拍照 + 诊断按钮
│   │   │   ├── Result.jsx            # 结果页：诊断卡片 + 防治方案 + 本地政策
│   │   │   └── Knowledge.jsx         # 知识库浏览（作物筛选+搜索+详情弹窗）
│   │   ├── components/
│   │   │   ├── CameraUpload.jsx      # 相册选择（主按钮）+ 拍照（次按钮）
│   │   │   ├── DiagnosisCard.jsx     # 识别结果卡片（置信度条+Top3）
│   │   │   ├── TreatmentPlan.jsx     # 综合防治方案展示（7维信息+农药标签）
│   │   │   ├── RegionSelector.jsx    # 省-市两级地区选择器
│   │   │   └── LoadingSpinner.jsx
│   │   └── services/api.js           # Axios API 调用封装
│   └── package.json
├── Dockerfile                         # 多阶段构建（Node 前端 + Python 后端+模型）
├── railway.json                       # Railway 部署配置
├── DEPLOY.md                          # Railway 部署指南
└── start.bat                          # Windows 本地一键启动
```

## AI 模型

- **模型**: `wambugu71/crop_leaf_diseases_vit`（ViT, ~21MB）
- **覆盖**: 4 作物（玉米、马铃薯、水稻、小麦）、9 病害
- **推理**: CPU < 1 秒，离线运行
- **下载**: `scripts/download_model_urllib.py`（urllib 方式，绕过 httpx SSL 问题）
- **加载**: `services/inference.py` 中的 `get_classifier()`，延迟加载

## 关键设计决策

1. **模型选型**: 使用 HuggingFace 预训练 ViT 而非自训 YOLO——免训练、体积小（21MB）、CPU 友好
2. **推理方式**: 模型下载到本地 `models/` 目录，`local_files_only=True`，生产环境不依赖 HF 网络
3. **前端托管**: 开发时 Vite 独立运行（:5173），生产时 FastAPI 托管前端 dist/——Railway 上一端口部署
4. **知识库**: 静态 JSON（`knowledge_base.json`），7 维信息（病原/症状/发生规律/农业防治/生物防治/化学防治/推荐农药）
5. **地区政策**: 内置 5 省演示数据，未来可扩展为数据库+爬虫
6. **移动端**: 相册为主（无 capture 属性）、拍照为次（capture="environment"），适配手机浏览器

## 注意事项

- Python 终端 GBK 编码问题：中文输出可能乱码，但 API JSON 响应正常（UTF-8）
- 网络环境有 TUN 代理时，httpx/huggingface_hub 可能 SSL 失败，用 urllib 下载模型
- Vite 开发模式 proxy 仅转发 `/api` 和 `/uploads`，生产模式前后端同源无需 proxy
- 模型文件约 21MB，gitignore 排除，Docker 构建时通过 urllib 重新下载
