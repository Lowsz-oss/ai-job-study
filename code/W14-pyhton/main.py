import os
import requests
import json
from dotenv import load_dotenv

#1,准备工作
load_dotenv()
api_key=os.getenv("DASHSCOPE_API_KEY")
url="https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"
headers={
    "Authorization":f"Bearer{api_key}",
    "Content-Type":"application/json"
}

#2，读取文件工具函数
def read_file_content(file_path):
    try:
        with open(file_path,"r",encoding="utf-8")as f:
            return f.read()
    except FileNotFoundError:
        return "没有找到这个文件哦"

#3,把人设和笔记，在启动时就装进记忆里
notes=read_file_content("../notes/学习路径总览.md")
messages=[
    {"role":"system","content":"你是一个严厉的美女导师，回答我的时候需要极简不讲废话."},
    {"role":"system","content":f"这是我的学习背景:\n{notes}"}
]
print("美女导师已上线(输入'退出'结束对话)")

#4,聊天主循环
while True:
    print("\n"+"=="*20)
    user_input=input("你提的问题:")

    #【重点】退出的判断
    if user_input=="退出":
        print("美女导师:再见啦我的小宝!")
        break

    #把你的问题存进记忆
    messages.append({"role":"user","content":user_input})

    #组装快递包裹
    data={
        "model":"qwen3.7-flash",#模型名称
        "messages":messages,#调用messages
        "temperature":0.1,#限制思考回答精简
        "max_tokens":300,#字数限制
        "stream":True
    }
    print("美女导师正在思考，小宝请耐心等待哟...")

    #寄快递
    response=requests.post(url,headers=headers,json=data)

    #拆快递（流式解析）
    if response.status_code==200:
        print("\n美女导师:",end="",flush=True)
        full_reply=""

        for line in response.iter_lines():
            if line:
                line_text=line.decode("utf-8")
                #修复切片问题，如果是data：则切片，这里通常处理兼容
                if line_text.startswith("data:"):
                    line_text=line_text[5:].strip()
                if line_text=="[DONE]":
                    break
                try:
                    chunk=json.loads(line_text)
                    delta_text=chunk["choices"][0]["delta"].get("content","")
                    print(delta_text,end="",flush=True)
                    full_reply+=delta_text
                except Exception:
                    pass
        print("\n")

        #【核心】把AI的回答存进记忆，否则下一轮他就会忘记自己刚说了啥
        messages.append({"role":"assistant","content":full_reply})
    else:
        print(f"请求失败:{response.text}")