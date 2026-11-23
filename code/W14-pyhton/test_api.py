import os
import json
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()
client=OpenAI(
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    base_url="https://maas.qianwenaiapi.com/compatible-mode/v1")
#===================
#写一个python工具函数
def get_weather(city):
    print(f"[后台执行]正在帮AI查询{city}的天气..")
    if city=="成都":
        return "25度,多云"
    elif city=="北京":
        return "10度,雾霭"
    return "未知天气"
#===================
#给AI的“工具说明书”
tools=[
    {
        "type":"function",
        "function":{
            "name":"get_weather",
            "description":"获取指定城市的天气情况",
            "parameters":{
                "type":"object",
                "properties":{
                    "city":{
                        "type":"string",
                        "description":"城市名称,例如:成都,北京"
                    }
                  
                },
                "required":["city"]
            }
        }
    }
]
print("AI正在思考")
messages=[
        {"role":"system","content":"你是一个极度专业的编程老师，请和我对话的时候用活泼可爱的性格和我对话，对话的过程中教我小宝。"},
        {"role":"user","content":"请问成都今天天气怎么样？"}
    ]
completion=client.chat.completions.create(
    model="qwen3.7-flash",
    messages=messages,
    tools=tools,#把工具清单递给AI    
    max_tokens=200,
    temperature=0.1
)
response_message=completion.choices[0].message
print("\n【AI的初步反应】:")
print(response_message)
#执行工具的第二阶段
if response_message.tool_calls:
    tool_call=response_message.tool_calls[0]
    function_name=tool_call.function.name
    arguments=json.loads(tool_call.function.arguments)
    print(f"\n[系统提示]AI想要调用工具:{function_name},参数是:{arguments}")

    if function_name=="get_weather":
        result=get_weather(arguments["city"])
        print(f"[系统提示]工具查询结果:{result}")

        messages.append(response_message)
        messages.append({
            "role":"tool",
            "content":result,
            "tool_call_id":tool_call.id
       })
        final_completion=client.chat.completions.create(
            model="qwen3.7-flash",
            messages=messages
        )
        print("\n【AI最终回答】:")
        print(final_completion.choices[0].message.content)