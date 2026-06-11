# 文件路径：04_first_agent.py
# 定义第一个 LangChain 工具：通过 wttr.in 查询真实天气
# API 文档：https://github.com/chubin/wttr.in

import json
import urllib.parse
import urllib.request

from dotenv import load_dotenv

# 加载 .env 中的环境变量（如 DEEPSEEK_API_KEY）
load_dotenv()

from langchain.tools import tool

# 步骤 1：用 @tool 装饰器定义一个工具
# 函数的文档字符串就是工具的描述，模型会根据描述来判断何时调用这个工具
@tool
def get_weather(city: str) -> str:
    """查询指定城市的天气情况。

    Args:
        city: 城市名称，如 "杭州"、"北京"
    """
    # 对城市名进行 URL 编码，支持中文及含空格的地名
    encoded_city = urllib.parse.quote(city)

    # wttr.in 免费天气 API，无需 API Key
    # format=j1  → JSON 格式，便于程序解析
    # lang=zh    → 中文描述（部分字段可能仍为英文）
    # m          → 公制单位（°C、km/h）
    url = f"https://wttr.in/{encoded_city}?format=j1&lang=zh&m"

    # 设置 User-Agent，避免被服务端拒绝
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "curl/7.64.1"},
    )

    try:
        # 发起 HTTP 请求，10 秒超时
        with urllib.request.urlopen(request, timeout=10) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        # 服务端返回 4xx / 5xx
        return f"查询 {city} 天气失败: HTTP {error.code}"
    except urllib.error.URLError as error:
        # 网络不可达、DNS 失败、超时等
        return f"查询 {city} 天气失败: {error.reason}"
    except (json.JSONDecodeError, KeyError, IndexError):
        # 响应不是合法 JSON，或缺少预期字段
        return f"无法解析 {city} 的天气数据"

    # 从 JSON 中提取当前天气（current_condition 是数组，取第一项）
    current = data["current_condition"][0]
    weather_desc = current["weatherDesc"][0]["value"]  # 天气状况，如 Sunny、Overcast
    temp = current["temp_C"]                             # 当前气温（°C）
    feels_like = current["FeelsLikeC"]                   # 体感温度（°C）
    humidity = current["humidity"]                       # 相对湿度（%）
    wind_speed = current["windspeedKmph"]                # 风速（km/h）
    wind_dir = current["winddir16Point"]                 # 风向（16 方位，如 NNE）

    # 组装为自然语言字符串，供 Agent 直接回复用户
    return (
        f"{city}：{weather_desc}，气温 {temp}°C，"
        f"体感 {feels_like}°C，湿度 {humidity}%，"
        f"风速 {wind_speed} km/h（{wind_dir}）"
    )


# 步骤 2：创建 Agent
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model

# 初始化模型
model = init_chat_model("deepseek:deepseek-v4-flash")

# 创建 Agent，传入模型和工具列表
agent = create_agent(
    model=model,
    tools=[get_weather],
    system_prompt="你是一个擅于使用工具来回答问题的助手。",
)



# 步骤 3：运行 Agent

# 构建输入消息
# 消息列表中的第一条通常是 HumanMessage（用户消息）
from langchain.messages import HumanMessage

inputs = {"messages": [HumanMessage(content="杭州和北京今天温差多少度？")]}

# invoke() 运行 Agent，返回最终状态
result = agent.invoke(inputs)

# 查看消息历史（包含 AI 的工具调用和工具返回结果）
print("=== 完整消息历史 ===")
for msg in result["messages"]:
    if msg.type == "tool":
        print(f"[tool {msg.name}] {msg.content}")
    else:
        print(f"[{msg.type}] {msg.content[:120]}")

print("\n=== 最终回复 ===")
# 最后一条 AI 消息就是最终答案
print(result["messages"][-1].content)


# 异步运行 Agent
import asyncio
from langchain.messages import HumanMessage


async def main():
    # ainvoke() 是 invoke() 的异步版本
    inputs = {"messages": [HumanMessage(content="杭州天气怎么样？")]}
    result = await agent.ainvoke(inputs)
    print(result["messages"][-1].content)


# 运行异步函数
asyncio.run(main())