# 部署到 Railway

## 前置条件

1. [GitHub](https://github.com) 账号，把项目推到一个仓库
2. [Railway](https://railway.app) 账号（可用 GitHub 登录）

## 第一步：推送到 GitHub

```bash
cd buxixi
git init
git add .
git commit -m "AI crop pest diagnosis system"
git branch -M main
git remote add origin <你的GitHub仓库地址>
git push -u origin main
```

## 第二步：在 Railway 部署

1. 打开 [railway.app](https://railway.app)，点 **New Project**
2. 选择 **Deploy from GitHub repo**
3. 连接你的 GitHub 账号，选择刚才推送的仓库
4. Railway 会自动检测 `Dockerfile` 并开始构建

## 构建过程（自动）

Railway 会：
1. 构建前端（Node.js → Vite → 静态文件）
2. 安装 Python 依赖（FastAPI + PyTorch + Transformers）
3. 下载 AI 模型（~21MB）
4. 启动服务（端口 8000）

首次构建大约 **5-8 分钟**，后续推送会自动重新部署。

## 验证部署

部署成功后 Railway 会给你一个域名，比如 `https://xxx.up.railway.app`：

- 浏览器打开 → 拍照/上传页面
- 加 `/docs` → API 文档
- 加 `/health` → 健康检查

用手机浏览器打开这个域名即可使用。

## 故障排查

| 问题 | 解决 |
|------|------|
| 构建超时 | Railway 免费版有 5 分钟限制，模型下载可能超时。在 Railway Settings → Builder 中增加 timeout |
| 内存不足 | 设为 1GB+（Settings → Service → Memory） |
| 模型加载失败 | 查看 Railway Logs，确认模型文件是否存在 |
| 前端空白 | 确认 `frontend/dist` 目录在构建时正确生成 |

## 替代方案：手动部署

如果 Railway 自动检测失败，可以用 Railway CLI：

```bash
# 安装 Railway CLI
npm i -g @railway/cli

# 登录
railway login

# 初始化并部署
railway init
railway up
```

## 本地测试生产模式

部署前可在本地验证 Docker 构建：

```bash
docker build -t crop-diagnosis .
docker run -p 8000:8000 crop-diagnosis
# 访问 http://localhost:8000
```
