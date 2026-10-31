# 第一题：自定义随机数模块
# 用到：import random、自定义模块、函数
# 题目：
# 新建一个文件 my_random.py。
# 在里面写一个函数 roll_dice()，功能是：返回 1 到 6 之间的随机整数（用 random.randint(1, 6)）。
# 新建一个文件 main.py，导入你刚刚写的 my_random。
# 调用 my_random.roll_dice()，打印结果。
# 期望输出： 每次运行，输出一个 1 到 6 之间的整数。
import random
def roll_dice():
    return (random.randint(1,6))
# 第二题：用 API 查天气（模拟 JSON 解析）
# 用到：requests、response.json()、字典取值
# 题目：
# 注意：为了不让你卡在网络问题，我们用免费公开的测试数据接口。
# 用 requests.get("https://httpbin.org/json") 发请求。
# 用 response.json() 把结果变成字典。
# 打印这个字典里 "slideshow" 键对应的字典的 "title" 值。
# 提示：
# 字典长这样：
# python
# {
#     "slideshow": {
#         "title": "Sample Slide Show",
#         ...
#     }
# }
# 所以取值应该是：
# python
# data["slideshow"]["title"]
# 期望输出：
# text
# Sample Slide Show
import requests
response=requests.get("https://httpbin.org/json")
data=response.json()
print(f"对应的键值{data["slideshow"],["title"]}")