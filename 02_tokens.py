from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

# 加载 .env 中的环境变量（如 DEEPSEEK_API_KEY）
load_dotenv()

model = init_chat_model("deepseek:deepseek-v4-flash", temperature=1)

question = "用一句话介绍菜鸟教程 RUNOOB"

# max_tokens=80：限制输出在 80 个 Token 以内
response_short = model.invoke(
    question,
    max_tokens=80
)
print(f"限制 80 tokens ({len(response_short.content)} 字符):")
print(response_short.content)
print()

# max_tokens=200：允许更长的输出
response_long = model.invoke(
    question,
    max_tokens=200
)
print(f"限制 200 tokens ({len(response_long.content)} 字符):")
print(response_long.content)