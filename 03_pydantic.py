from dotenv import load_dotenv
load_dotenv()

from pydantic import BaseModel, Field
from langchain.chat_models import init_chat_model

# 用 Pydantic 定义工具的参数结构，继承自 Pydantic 的 BaseModel
class WeatherInput(BaseModel):
    #Pydantic 类本身的文档字符串，会被 LangChain 当作 工具的描述 （description）发给 LLM。
    """查询指定城市的天气情况"""
    # 定义一个 必填 参数 city ，类型是字符串。
    # Field(description=...) 里的描述会作为 参数说明 发给 LLM。
    city: str = Field(description="城市名称，如 杭州、北京")
    # 定义一个 可选 参数 unit ，类型是字符串，默认值是 "celsius"。
    # Field(default=..., description=...) 里的描述会作为 参数说明 发给 LLM。
    unit: str = Field(
        default="celsius",
        description="温度单位，celsius（摄氏度）或 fahrenheit（华氏度）"
    )

class CalculatorInput(BaseModel):
    """执行数学计算"""
    expression: str = Field(
        description="要计算的数学表达式，如 '(3 + 5) * 2'"
    )

model = init_chat_model("deepseek:deepseek-v4-flash", temperature=0)

# 传入 Pydantic 模型，LangChain 自动转换为工具描述
model_with_tools = model.bind_tools([WeatherInput, CalculatorInput])

# 测试复杂场景
response = model_with_tools.invoke(
    "北京今天多少度？顺便帮我算一下 123 * 456"
)

print(f"模型请求了 {len(response.tool_calls)} 个工具调用：")
for tc in response.tool_calls:
    print(f"  {tc['name']}({tc['args']})")