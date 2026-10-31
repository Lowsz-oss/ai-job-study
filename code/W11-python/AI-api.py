# 第一题：保存并读取你的用户信息（API + JSON）
# 用到：requests、response.json()、json.dump、json.load
# 题目：
# 请求 "https://api.github.com/users/octocat"。
# 转成字典 data。
# 从 data 里提取 "id" 和 "type"，组装成新字典 user_info = {"id": ..., "type": ...}。
# 把 user_info 存进 user_info.json。
# 用 json.load 读回 user_info.json，并打印 id 和 type。
# 期望输出（类似）：
# text
# 583231
# User
import requests
import json
response=requests.get("https://api.github.com/users/octocat")
data=response.json()
user_info={"id":data["id"],"type":data["type"]}
with open("user_info.json","w",encoding="utf-8")as f:
    json.dump(user_info,f,ensure_ascii=False)
with open("user_info.json","r",encoding="utf-8")as f:
    x=json.load(f)
print(user_info["id"])
print(user_info["type"])
# 第二题：模拟 AI 聊天记录（自定义模块 + JSON 文件读写）
# 用到：自定义模块、json、文件读写
# 题目：
# 新建一个文件 chat_tools.py，写两个函数：
# save_chat(history, filename)：把聊天记录（字典列表）存进指定的 JSON 文件。
# load_chat(filename)：从指定文件读回聊天记录。
# 新建文件 chat_main.py，导入你写的 chat_tools。
# 在 chat_main.py 里造一个列表 history = [{"user": "你好"}, {"ai": "你好，我是AI"}]。
# 调用 chat_tools.save_chat(history, "chat.json")。
# 调用 data = chat_tools.load_chat("chat.json")。
# 打印 data。
# 期望输出：
# text
# [{'user': '你好'}, {'ai': '你好，我是AI'}]