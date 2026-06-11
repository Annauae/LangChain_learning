from langchain.chat_models import init_chat_model
from dotenv import load_dotenv

# 加载 .env 中的环境变量（如 DEEPSEEK_API_KEY）
load_dotenv()
# 某些模型支持 seed 参数，用于获得确定性的输出
# 相同的 seed + 相同的输入 = 相同的输出
model = init_chat_model("deepseek:deepseek-v4-flash", seed=43, temperature=0)
resp1 = model.invoke("一句话介绍菜鸟教程")
resp2 = model.invoke("一句话介绍菜鸟教程")
print(f"第1次: {resp1.content}")
print(f"第2次: {resp2.content}")
print(f"seed=43, 结果相同: {resp1.content == resp2.content}")