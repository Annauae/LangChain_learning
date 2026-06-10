from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

# 加载 .env 中的环境变量（如 DEEPSEEK_API_KEY）
load_dotenv()
# top_p 是另一种控制随机性的方式
# 模型只会从累积概率达到 top_p 的词中采样
# top_p=0.1 表示只从最高概率的 10% 的词中选择
model = init_chat_model(
    "deepseek:deepseek-v4-flash",
    top_p=0.9,       # 只考虑累积概率前 90% 的词
)

response = model.invoke("介绍菜鸟教程 RUNOOB，内容不超过100字")
print(response.content[:100])

model = init_chat_model(
    "deepseek:deepseek-v4-flash",
    top_p=0.1,       # 只考虑累积概率前 10% 的词
)

response = model.invoke("介绍菜鸟教程 RUNOOB，内容不超过100字")
print(response.content[:100])