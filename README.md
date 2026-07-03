# AI农作物病虫害"手机问诊"系统

基于AI图像识别的农作物病虫害诊断与防治方案推荐系统。农户用手机拍照，AI即时识别病虫害类型，并给出本地化综合防治方案。

## 技术栈

| 层 | 技术 |
|---|------|
| AI模型 | Vision Transformer (ViT)，HuggingFace 预训练模型 |
| 推理框架 | PyTorch + Transformers |
| 后端 | Python FastAPI |
| 前端 | React 18 + Vite + TailwindCSS（移动端响应式） |
| 数据库 | SQLite |

## 支持作物与病害

当前模型覆盖 **4种主粮作物、9种常见病害**:

| 作物 | 病害 |
|------|------|
| 🌽 玉米 | 锈病、灰斑病 |
| 🥔 马铃薯 | 早疫病、晚疫病 |
| 🌾 水稻 | 稻瘟病、胡麻斑病 |
| 🌿 小麦 | 叶锈病、条锈病 |

## 快速启动

### 环境要求
- Python 3.10+
- Node.js 18+

### 一键启动（Windows）
双击 `start.bat`

### 手动启动

```bash
# 1. 启动后端
cd backend
pip install -r requirements.txt
python run.py
# → http://localhost:8000

# 2. 启动前端（新终端）
cd frontend
npm install
npx vite --host 0.0.0.0 --port 5173
# → http://localhost:5173
```

### 使用流程

1. 用手机浏览器打开 `http://<电脑IP>:5173`
2. 选择所在地区（可选，用于获取本地化政策推荐）
3. 拍照或上传作物叶片/果实照片
4. 1-2秒内获得诊断结果和综合防治方案

## 项目结构

```
buxixi/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI 入口
│   │   ├── config.py            # 配置
│   │   ├── routers/             # API 路由
│   │   │   ├── diagnosis.py     # 图片上传 + 诊断
│   │   │   ├── knowledge.py     # 知识库
│   │   │   └── region.py        # 地区政策
│   │   ├── services/
│   │   │   ├── inference.py     # 模型推理
│   │   │   ├── recommendation.py # 防治方案匹配
│   │   │   └── region_service.py # 地区政策数据
│   │   ├── models/schemas.py    # 数据模型
│   │   └── data/
│   │       └── knowledge_base.json  # 病虫害知识库
│   ├── models/                  # 预训练模型缓存
│   ├── scripts/
│   │   └── download_model_urllib.py
│   └── run.py
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── Home.jsx         # 首页：拍照/上传
│   │   │   ├── Result.jsx       # 诊断结果
│   │   │   └── Knowledge.jsx    # 知识库浏览
│   │   ├── components/
│   │   │   ├── CameraUpload.jsx  # 图片上传
│   │   │   ├── DiagnosisCard.jsx # 诊断结果卡片
│   │   │   ├── TreatmentPlan.jsx # 防治方案展示
│   │   │   ├── RegionSelector.jsx# 地区选择器
│   │   │   └── LoadingSpinner.jsx
│   │   └── services/api.js      # API 调用
│   └── package.json
└── start.bat                    # 一键启动脚本
```

## API 文档

启动后端后访问 http://localhost:8000/docs 查看 Swagger 文档。

### 主要接口

- `POST /api/diagnose` — 上传图片 + 地区ID，返回诊断结果 + 防治方案
- `GET /api/knowledge` — 知识库列表（可按作物、关键词筛选）
- `GET /api/knowledge/{disease_name}` — 病害详情
- `GET /api/regions` — 地区层级树
- `GET /api/regions/{id}/policy` — 地区政策

## 许可

仅供学习和研究使用。
