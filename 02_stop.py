from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

# 加载 .env 中的环境变量（如 DEEPSEEK_API_KEY）
load_dotenv()

model = init_chat_model("deepseek:deepseek-v4-flash")

# stop 参数指定停止序列，模型遇到这些词时会立即停止生成
response = model.invoke(
    "列出五个编程学习网站，每个一行",
    stop=["\n"]  # 遇到换行就停止，只返回第一个
)
print(f"限制 stop=['\\n']: {response.content}")