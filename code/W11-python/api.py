# 现在做靶向题 2（专治数据没接住）
# 题目：
# 写一段代码，请求 "https://httpbin.org/json"。
# 只写 response.json()，不要赋值给任何变量。
# 下一行直接写 print(data["slideshow"]["title"])。
# 运行，把报错原文贴给我。
# 目的：让你亲眼看到，没拿变量接住处理好的数据，后面直接用它，Python 会怎么骂你。
# 写，跑，贴报错原文。
import requests
response=requests.get("https://httpbin.org/json")
data=response.json()
print(data["slideshow"]["title"])