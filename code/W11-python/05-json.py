# 第一题：JSON 版图书管理系统（增、查、存）
# 用到：class、self、列表、import json、json.dump、json.load、try/except FileNotFoundError
# 题目：
# 写一个 Book 类和 Library 类，把数据存进 books.json，而不是 txt。
# Book 类：
# __init__(self, title, author)
# to_dict(self)：返回一个字典 {"title": self.title, "author": self.author}。
# Library 类：
# __init__(self)：建一个空列表 self.books = []，并调用 self.load_data() 从文件读取已有图书。
# load_data(self)：用 try/except FileNotFoundError 读取 books.json。如果文件存在，用 json.load 读出字典列表，然后循环创建 Book 对象追加到 self.books。
# save_data(self)：把 self.books 里的每个对象用 to_dict() 变成字典，存进一个列表，用 json.dump 覆盖写入 books.json（注意 ensure_ascii=False 和 encoding="utf-8"）。
# add_book(self, title, author)：创建 Book 对象，追加到列表，调用 save_data()。
# show_all(self)：遍历打印每本书。
# 测试：
# 创建 lib = Library()。
# 添加两本书：《三体》刘慈欣，《活着》余华。
# 调用 lib.show_all()。
# 退出程序，重新运行，再次创建 lib = Library()，再调用 lib.show_all()，看数据还在不在。
# 文件： code/W11-python/07-json-library.py
class Book:
    def __init__(self,title,author):
        self.title=title
        self.author=author
    def to_dict(self):
        return {"title":self.title,"authir":self.author}
import json
book_list=[
    {"title":"三体","author":"刘慈欣"},
    {"title":"活着","author":"余华"}
]
with open("book.json","w",encoding="utf-8")as f:
    json.dump(book_list,f,ensure_ascii=False)
print("保存成功")
with open("test,json","r",encoding="utf-8")as f:
    data=json.dump(f)
books=[]
b=Book("三体","刘慈欣")
d=b.to_dict()
print(d)
print(type(d))
# 第二题：JSON 版的 AI 聊天记录（改、删）
# 用到：class、import json、异常处理、列表操作、self.books.remove
# 题目：
# 复用第一题的思路，做一个 ChatSession 类，把聊天记录存进 chat.json
# Message 类：
# __init__(self, role, content)
# to_dict(self)：返回 {"role": self.role, "content": self.content}。
# ChatSession 类：
# __init__(self)：建 self.history = []，调用 load_data()。
# load_data()：读取 chat.json 并恢复对象（用 try/except FileNotFoundError）。
# save_data()：把 self.history 转为字典列表并保存。
# send_message(self, role, content)：创建对象，加入列表，保存。
# show_history(self)：打印所有记录。
# delete_last(self)（新增删除功能）：如果列表不为空，用 self.history.pop() 删掉最后一条，并调用 save_data() 保存。
# 测试：
# 发三条消息。
# 打印历史。
# 调用 delete_last() 删一条。
# 再打印历史（确认最后一条没了）。
# 退出重开，调用 show_history() 确认历史依然在。