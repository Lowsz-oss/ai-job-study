# 第一题：保存并读取成绩单（JSON）
# 用到：import json、json.dump、json.load、with open
# 题目：
# 创建一个字典 scores = {"张三": 85, "李四": 92, "王五": 78}。
# 把这个字典用 json.dump 存进 scores.json 文件（注意：加上 ensure_ascii=False 和 encoding="utf-8"）。
# 用 json.load 读出来，打印读到的数据，并打印它的类型。
# 期望输出：
# text
# {'张三': 85, '李四': 92, '王五': 78}
# <class 'dict'>
import json
scores={"张三":85,"李四":92,"王五":78}
with open("json.scores","w",encoding="utf-8")as f:
    json.dump(scores,f,ensure_ascii=False)
with open("json.scores","r",encoding="utf-8")as f:
    x=json.load(f)
print(x)
print(type(x))
# 文件： code/W11-python/03-json-test.py
# 第二题：获取并解析网络 JSON
# 用到：import requests、response.json()、字典取值
# 题目：
# 用 requests.get("https://api.github.com") 发请求。
# 用 response.json() 把返回的文本转成字典。
# 打印这个字典里 "current_user_url" 这个键的值。
# 期望输出：
# text
# https://api.github.com/user
# 提示：
# response.json() 等于 json.loads(response.text)，requests 帮我们封装好了
import requests
response=requests.get("https://api.github.com")
data=response.json()
print(data["current_user_url"])