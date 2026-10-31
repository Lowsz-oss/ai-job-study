# 题目：保存并读取你的 GitHub 公开信息
# （用刚才能连通的 GitHub 接口）
# 要求：
# 用 requests.get 请求 "https://api.github.com/users/octocat"。
# 用 response.json() 把返回结果变成字典 data。
# 从字典里提取 "name"（名字）和 "public_repos"（仓库数），组装成一个新字典，比如 info = {"name": ..., "public_repos": ...}。
# 把 info 存进文件 my_info.json（记得加上 ensure_ascii=False 和 encoding="utf-8"）。
# 写完之后，立刻用 json.load 把 my_info.json 读回来，打印 name 和 public_repos。
# 期望输出：
# text
# The Octocat
# 8
import requests
import json
response=requests.get("https://api.github.com/users/octocat")
data=response.json()
info={"name":data["name"],"public_repos":data["public_repos"]}
with open("my_info.json","w",encoding="utf-8")as f:
    json.dump(info,f,ensure_ascii=False)
with open("my_info.json","r",encoding="utf-8")as f:
    x=json.load(f)
print(x)
print(data["name"])
print(data["public_repos"])