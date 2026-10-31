# 第一题：模块化 JSON 存取
# 用到：自定义模块、json、文件读写
# 题目：
# 新建一个文件 my_json_tools.py，在里面写两个函数：
# save_to_file(data, filename)：接收一个字典，把它存进指定的 JSON 文件（用 json.dump，记得加 ensure_ascii=False）。
# load_from_file(filename)：接收一个文件名，读出里面的 JSON 数据并返回（用 json.load）。
# 新建文件 main_use.py，导入你刚刚写的 my_json_tools。
# 在 main_use.py 里：
# 造一个字典 user = {"name": "小明", "age": 20}
# 调用 my_json_tools.save_to_file(user, "user.json")
# 调用 data = my_json_tools.load_from_file("user.json")
# 打印 data
# 期望输出：
# text
# {'name': '小明', 'age': 20}
# (并且你的文件夹里会多出一个 user.json 文件)
import json
def save_to_file(data,filename):
    with open(filename,"w",encoding="utf-8")as f:
        json.dump(data,f,ensure_ascii=False)
def load_from_file(filename):
    with open(filename,"r",encoding="utf-8")as f:
        return json.load(f)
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
response.json()
with open("response","w",encoding="utf-8")as f:
    json.dump("slideshow.json",f,ensure_ascii=False)
with open("slideshow.json","r",encoding="utf-8")as f:
    content=f.read()
print(content[:50])
