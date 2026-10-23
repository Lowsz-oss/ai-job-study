# 题目：AI 对话管理系统
# 用到：class、__init__、self、列表、for、if/else、return
# 要求：
# 写一个 Message 类：
# __init__ 接收 role（角色，比如 "user" 或 "ai"）和 content（内容）。
# 写一个 show 方法，打印：[角色] 内容（例如：[user] 你好）。
# 写一个 ChatSession 类（对话会话）：
# __init__ 里建一个空列表 self.history = []，用来存聊天记录。
# 写一个 send_message(self, role, content) 方法：在方法里创建一个 Message 对象，并把它加进 self.history 列表里。
# 写一个 show_history(self) 方法：遍历列表，调用每一条消息的 show() 方法。
# 写一个 clear_history(self) 方法：清空整个聊天记录列表。
# 在类外面测试：
# 创建会话 session = ChatSession()。
# 发送一条用户消息：session.send_message("user", "你好，你是谁？")。
# 发送一条 AI 回复：session.send_message("ai", "我是一个AI助手。")。
# 发送一条用户消息：session.send_message("user", "今天天气怎么样？")。
# 调用 session.show_history()，打印全部聊天记录。
# 调用 session.clear_history()，清空记录。
# 再次调用 session.show_history()，确认已经清空。
# 期望输出：
# text
# --- 聊天记录 ---
# [user] 你好，你是谁？
# [ai] 我是一个AI助手。
# [user] 今天天气怎么样？
# --- 聊天记录 ---
# （这里什么都不输出，因为清空了）
class Message:
    def __init__(self,role,content):
        self.role=role
        self.content=content
    def show(self):
        print(f"角色：{self.role},内容：{self.content}")
class Chatsession:
    def __init__(self):
        self.history=[]
    def send_message(self,role,content):
        msg=Message(role,content)
        self.history.append(msg)
    def show_history(self):
        for i in self.history:
            i.show()
    def clear_history(self):
        self.history.clear()
session=Chatsession()
session.send_message("user","你好，你是谁？")
session.send_message("ai","我是一个AI助手。")
session.send_message("user","今天天气怎么样？")
session.show_history()
session.clear_history()