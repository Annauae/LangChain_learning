from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

# 加载 .env 中的环境变量（如 DEEPSEEK_API_KEY）
load_dotenv()

# 生产环境推荐配置
model = init_chat_model(
    "deepseek:deepseek-v4-flash",

    # 单次请求最多等待 30 秒
    timeout=30,

    # 失败后最多重试 3 次（总共 4 次请求机会）
    max_retries=3,
)

# 模拟正常调用
try:
    response = model.invoke("菜鸟教程 RUNOOB 是什么？")
    print(f"调用成功: {response.content[:50]}...")
except Exception as e:
    print(f"调用失败: {e}")