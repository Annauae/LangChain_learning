from langchain_deepseek import ChatDeepSeek
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv
import os
load_dotenv()

# =========================
# 配置 DeepSeek API Key
# =========================

apiKey = os.getenv("DEEPSEEK_API_KEY") # 设置你的 DeepSeek API Key

# =========================
# 创建 DeepSeek 模型
# =========================

llm = ChatDeepSeek(
    api_key=apiKey,
    model="deepseek-v4-flash",
    temperature=0.7,
    max_tokens=1024,
    timeout=60,
    max_retries=3
)

# =========================
# 构造聊天消息
# =========================

for chunk in llm.stream("请介绍 Python"):
    print(chunk.content, end="", flush=True)