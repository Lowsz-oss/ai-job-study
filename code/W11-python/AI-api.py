# # 第一题：保存并读取你的用户信息（API + JSON）
# # 用到：requests、response.json()、json.dump、json.load
# # 题目：
# # 请求 "https://api.github.com/users/octocat"。
# # 转成字典 data。
# # 从 data 里提取 "id" 和 "type"，组装成新字典 user_info = {"id": ..., "type": ...}。
# # 把 user_info 存进 user_info.json。
# # 用 json.load 读回 user_info.json，并打印 id 和 type。
# # 期望输出（类似）：
# # text
# # 583231
# # User
# import requests
# import json
# response=requests.get("https://api.github.com/users/octocat")
# data=response.json()
# user_info={"id":data["id"],"type":data["type"]}
# with open(".json","w",encoding="utf-8")as f:
#     json.dump(user_info,f,ensure_ascii=False)
# with open("user_info.json","r",encoding="utf-8")as f:
#     x=json.load(f)
# print(user_info["id"])
# print(user_info["type"])

# 📝 题目要求
# 第一步：建一个类（W10）
# 写一个 Student 类：
# 属性：name（姓名）、scores（成绩列表）。
# 方法 to_dict(self)：返回 {"name": self.name, "scores": self.scores}。
# 第二步：写两个独立的文件操作函数（W07/W09/W11）
# save_data(data, filename)：把数据（列表或字典）存进 JSON 文件（记得用 ensure_ascii=False）。
# load_data(filename)：从 JSON 文件读取数据。必须加 try/except FileNotFoundError，如果文件不存在，返回 []（空列表）。
# 第三步：写主程序逻辑（W04/W05/W06/W08）
# 写一个函数 main()，在里面写一个 while True 循环，打印如下菜单：
# text
# 1. 录入学生
# 2. 查看所有学生
# 3. 退出
# 如果选 1（录入学生）：
# 让用户输入姓名。
# 让用户输入成绩，要求用逗号分隔（比如输入 80,90,100）。
# 用 .split(",") 把字符串切成列表。
# 把列表里的字符串成绩转成整数（用循环或者列表推导式）。
# 造一个 Student 对象，用 to_dict() 变成字典。
# 把这个字典加到总数据列表里。
# 调用 save_data 把最新的总数据存进 students.json。
# 如果选 2（查看）：
# 调用 load_data 读回数据。
# 遍历打印每个学生的名字和成绩。
# 如果选 3：break 退出。
import json
class Student:
    def to_dict(name,scores,self):
        self.name=name
        self.scores=scores
        return{"name":self.name,"scores":self.scores}
def save_data(data,filename):
    with open(data,"w",encoding="utf-8")as f:
        json.dump(filename,"w",ensure_ascii="Felse")
