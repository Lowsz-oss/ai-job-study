# 第二题：从网络获取数据并存文件
# 用到：requests、json.dump、文件读写
# 题目：
# 用 requests.get("https://httpbin.org/json") 拿到数据。
# 用 response.json() 解析成字典。
# 把这个字典存进 slideshow.json 文件里（记得处理中文，加 ensure_ascii=False）。
# 打开 slideshow.json，把里面的内容读取出来，打印前 50 个字符。
# 期望输出（类似）：
# text
# {"slideshow": {"author": "Yours Truly", "date": "date of p
# 提示：
# 存文件：with open(...) as f: json.dump(...)
# 读文件：with open(...) as f: content = f.read()
# 打印：print(content[:50])
import requests
response=requests.get("https://httpbin.org/json")
data=response.json()
import json
with open("slideshow.json","w",encoding="utf-8")as f:
    json.dump(data,f,ensure_ascii=False)
with open("slideshow.json","r",encoding="utf-8")as f:
    content=f.read()
print(content[:50])