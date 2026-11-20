# # W10 实战题：用类管理学生
# # 新建 review_w10.py。
# # 任务：
# # 定义一个 Student 类。
# # 写 __init__ 方法，接收 name 和 score。
# # 在类里写一个方法 is_pass(self)：如果 score >= 60 返回 True，否则返回 False。
# # 在类里写一个方法 get_info(self)：用 f-string 返回字符串 "姓名: xxx, 分数: xxx"。
# # 主流程
# # 用这个类实例化两个学生：张三（85分），李四（55分）。
# # 循环调用这两个学生的 get_info() 和 is_pass() 打印出来。
# # 提示骨架（照着这个填内容）：
# # python
# # class Student:
# #     def __init__(self, name, score):
# #         # 用 self 接收传进来的 name 和 score
# #         pass
# #     def is_pass(self):
# #         # 写 if 判断
# #         pass
# #     def get_info(self):
# #         # 写 return 拼接字符串
# #         pass
# # # 主流程
# # s1 = Student("张三", 85)
# # # 调用并打印
# # 去写，写完跑通贴给我。记住，类里面所有的方法第一个参数必须是 self，传参的时候不用传 self。 开始！
# class Student:
#     def __init__(self,name,score):
#         self.name=name
#         self.score=score
#     def is_pass(self):
#         if self.score>=60:
#             return True
#         else:
#             return False
#     def get_info(self):
#         return f"姓名:{self.name},分数:{self.score}"
# s1=Student("张三",85)
# s2=Student("李四",55)
# studen_list=[s1,s2]
# for i in studen_list:
#     print(i.get_info())
#     print(f"是否及格:{i.is_pass()}")
# 现在，进入 W11（模块与第三方库）。这是你阶段一结束前的最后一块拼图，也是你进入阶段二（大模型开发）最重要的基本功——因为以后调大模型 API，全是靠第三方库！
# 按照我上一条说的做，打开终端，敲下面这行命令，把 requests 库装进你的虚拟环境：
# bash
# pip install requests
# （你会看到下载进度条，最后显示 Successfully installed requests）
# 装完之后，新建 review_w11.py，敲下面这段代码：
# pytho
# import requests
# # 访问一个公开的测试接口（随便返回一段话）
# url = "https://api.vvhan.com/api/ian/one"
# response = requests.get(url)
# # 打印返回的状态码（200 表示成功
# print("状态码:", response.status_code)
# # 打印返回的文本内容
# print("接口返回内容:", response.text)
# 注意：
# 网络请求可能会慢几秒，耐心等。
# 如果报错（比如网络连不上、超时），直接把报错原文贴过来，这正好是 W09（异常处理）的绝佳实战复习。
# 跑通之后，顺手在终端敲一句 pip freeze > requirements.txt，把你安装的依赖冻结下来。
# 去跑！跑通贴输出。跑完这个，你 W01-W11 就全部复习通关了
# import requests
# url="https://www.baidu.com"
# response=requests.get(url)
# print("状态码:",response.status_code)
# print("接口返回内容:",response.text)