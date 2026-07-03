# AI农作物病虫害"手机问诊"系统

手机打开网页 → 从相册选照片 → AI 秒出诊断 + 防治方案 + 本地农药推荐。

## 技术栈

| 层 | 技术 |
|---|------|
| AI模型 | Vision Transformer (ViT), HuggingFace 预训练, ~21MB |
| 推理框架 | PyTorch + Transformers, CPU < 1秒 |
| 后端 | Python FastAPI |
| 前端 | React 18 + Vite + TailwindCSS（移动端响应式） |
| 部署 | Docker → Railway |

## 支持作物与病害

| 作物 | 病害 |
|------|------|
| 🌽 玉米 | 锈病、灰斑病 |
| 🥔 马铃薯 | 早疫病、晚疫病 |
| 🌾 水稻 | 稻瘟病、胡麻斑病 |
| 🌿 小麦 | 叶锈病、条锈病 |

## 部署到 Railway

```bash
# 1. 推送到 GitHub
git remote add origin <你的仓库>
git push -u origin main

# 2. 打开 railway.app
#    New Project → Deploy from GitHub → 选仓库
#    5-8 分钟后拿到域名

# 3. 手机浏览器打开域名即可使用
```

详见 [DEPLOY.md](DEPLOY.md)

## 本地开发

```bash
# 后端
cd backend && pip install -r requirements.txt && python run.py

# 前端（新终端）
cd frontend && npm install && npx vite --host 0.0.0.0 --port 5173
```

开发模式：前端 :5173，后端 :8000，Vite 自动代理 API。

## 生产模式

```bash
cd frontend && npx vite build   # 构建前端
cd backend && python run.py      # 单端口 :8000，前后端一体
```

## API

- `POST /api/diagnose` — 上传图片 + 地区ID → 诊断结果 + 防治方案 + 本地政策
- `GET /api/knowledge` — 知识库（支持作物/关键词筛选）
- `GET /api/regions` — 省-市地区树
- `GET /api/health` — 健康检查

详见 `/docs` (Swagger)
