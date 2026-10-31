# 第一题：查询并保存 GitHub 信息
# 用到：requests、response.json()、嵌套字典取值、json.dump、文件读写
# 题目：
# 用 requests.get("https://api.github.com/users/octocat") 发请求（这是 GitHub 官方的一个测试账号）。
# 把返回的数据转成字典 data。
# 从字典中提取出这个用户的 "name" 和 "public_repos"（公开仓库数量），存到一个新字典里，比如 {"name": ..., "public_repos": ...}。
# 把这个新字典用 json.dump 存进文件 octocat.json（注意加 ensure_ascii=False 和 encoding="utf-8"）。
# 打印 "保存成功"。
# 期望输出：
# text
# 保存成功
# (并且你的文件夹里会多出一个 octocat.json，打开能看到亚瑟的名字和仓库数)
# import requests
# import json
# response=requests.get("https://api.github.com/users/octocat")
# data=response.json()
# octocat={"name":data["name"],"public_repos":data["public_repos"]}
# with open("octocat.json","w",encoding="utf-8")as f:
#     json.dump(octocat,f,ensure_ascii=False)
# with open("octocat.json","r",encoding="utf-8")as f:
#     x=json.load(f)
# print(f"{x}保存成功")
# 第二题：读取文件并格式化输出
# 用到：json.load、文件读取、for 循环、f-string
# 题目：
# 用 json.load 读取你刚才保存的 octocat.json 文件，得到字典 data。
# 遍历这个字典，用 for k, v in data.items(): 把里面的键值对打印出来，格式为：属性：xxx，值：xxx。
# 期望输出（类似）：
# text
# 属性：name，值：The Octocat
# 属性：public_repos，值：8
# import json
# with open("octocat.json","r",encoding="utf-8")as f:
#     data=json.load(f)
# for k,v in data.items():
# #     print(f"属性:{k},值:{v}")
# 实战题：抓取随机笑话并保存
# 用到：requests、response.json()、json.dump、json.load
# 背景： https://official-joke-api.appspot.com/random_joke 是一个免费的笑话 API。
# 要求：
# 发请求到 https://official-joke-api.appspot.com/random_joke。
# 把返回的数据转成字典 data。
# 从 data 里提取 "setup"（笑话开头）和 "punchline"（笑话包袱），存进一个新字典，比如 joke = {"setup": ..., "punchline": ...}。
# 把 joke 用 json.dump 存进 joke.json（注意处理中文，不需要处理，因为是英文）。
# 再读回来，用 json.load 读出 joke.json，打印 setup 和 punchline。
# 期望输出（类似）：
# text
# Setup: Why don't scientists trust atoms?
# Punchline: Because they make up everything.
import requests
import json
response=requests.get("https://official-joke-api.appspot.com/random_joke")
data=response.json()
joke={"setup":data["setup"],"punchline":data["punchline"]}
with open("joke.json","w",encoding="utf-8")as f:
    json.joke(joke,"w",ensure_ascii=False)
with open("joke.json","r",encoding="utf-8")as f:
    x=json.load(f)
print("setup","punchline")
