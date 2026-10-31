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
print(data["slideshow"]["title"])