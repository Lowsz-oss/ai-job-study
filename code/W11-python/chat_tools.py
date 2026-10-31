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
import json
def save_chat(history,filename):
    with open(filename,"w",encoding="utf-8")as f:
        json.dump(history,f,ensure_ascii=False)
def load_chat(filename):
    with open(filename,"r",encoding="utf-8")as f:
        x=json.load(f)
    return x