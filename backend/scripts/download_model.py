"""
下载预训练模型到本地缓存目录。
首次运行时会自动下载（约 350MB），之后使用缓存。
"""
import sys
sys.path.insert(0, ".")

from app.config import MODEL_NAME, MODEL_CACHE_DIR
from app.services.inference import get_classifier

def main():
    print(f"正在下载/加载模型: {MODEL_NAME}")
    print(f"缓存目录: {MODEL_CACHE_DIR}")
    MODEL_CACHE_DIR.mkdir(parents=True, exist_ok=True)

    try:
        classifier = get_classifier()
        print("✅ 模型加载成功！")

        # 简单测试
        print("模型配置:", classifier.model.config.id2label.get(0, "N/A"))
        print(f"模型类别数: {len(classifier.model.config.id2label)}")
        print("\n模型已就绪，可以启动后端服务：")
        print("  python run.py")

    except Exception as e:
        print(f"❌ 模型加载失败: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
