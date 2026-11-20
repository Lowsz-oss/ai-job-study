# 期末考试项目：班级成绩管理系统
# 需求：
# 做一个控制台程序，运行后能循环显示菜单，让用户选择功能：
# text
# 1. 录入学生成绩
# 2. 查看所有学生
# 3. 统计班级平均分
# 4. 保存并退出
# 具体要求（每个选项背后的技术点）：
# 菜单循环（W03、W04）：
# 用 while True 显示菜单，接收 input() 用户输入的选择，根据选择去执行对应的功能。
# 录入学生成绩（W02、W05、W06）：
# 让用户输入学生的姓名、分数。用字典组装成 {"name": "张三", "score": 85}，存进一个全局的列表里。
# 查看所有学生（W04、W08）：
# 遍历列表，用 f-string 格式化打印每个人的姓名和分数。如果列表是空的，提示“暂无数据”。
# 统计平均分（W04、W06）：
# 遍历列表，累加分数，算出平均分并打印。如果列表没数据，提示“没有数据可算”。
# 保存并退出（W09、W10、异常处理）：
# 把列表里的数据用 with open() 写入到一个 records.txt 文件里。
# 打印“保存成功”，然后 break 退出 while 循环。
# 必须用 try/except 包住整数输入：如果用户在第 1 步输入分数时输入了字母（比如 "abc"），程序不能崩溃，要提示“输入错误，请输入数字”。
# 面向对象（W10）
# 不要光用字典。定义一个 Student 类，初始化姓名和分数。在第 1 步录入时，把数据实例化成对象存进列表。第 3 步遍历列表时，调用对象的 .get_info() 方法打印。保存文件时，提取对象的属性写入。
# 规矩：
# 自己新建 final_project.py。
# 我不给你骨架，你自己从 def main(): 或者全局变量开始写。
# 写一步测一步。 不要一口气全写完，写完录入就测录入，测通了再写查看。
# 卡住了，直接把（报错 + 你写到哪一步的代码 + 你试过的思路）发给我。
# 你不是觉得我提示的题太简单吗？现在这就是你的试金石。开始写吧，把这个项目写出来，你才算真正的“通关 W01-W11”。
# student_list=[]
# with open("records.txt","w",encoding="utf-8")as f:
#     for i in student_list:
#         f.write("王帅哥",85\n)
#         i=i.strip()
# class Student:
#     def __init__(self,name,score):
#         self.name=name
#         self.score=score
#     def add_student(self):
#         return f"姓名:{"self.name"},分数:{"self.score"}"
# x=Student("张三",85)
# x.add_student()
# while True:
#     print(1,"录入学生成绩")
#     print(2,"查看所有学生")
#     print(3,"统计班级平均分")
#     print(4,"保存并退出")
#     choice=input("请输入你的选择:")
#     if choice=="1":
#         name=input("请输入你的姓名:")
#         try:
#             score=int(input("请输入你的分数:"))
#             scores=Student(name,score)
#             student_list.append(scores)
#             print("录入成功")
#         except ValueError:
#             print("输入无效,必需是数字")
#     elif choice=="2":
#         if len(student_list)==0:
#             print("暂无数据,请先录入")
#         else:
#             for i in student_list:
#                 print(f"姓名:{i.name},分数:{i.score}")
#     elif choice=="3":
#         if len(student_list)==0:
#             print("没有数据可算")
#         else:
#             total=0
#             for i in student_list:
#                 total+=i.score
#             avg=total/len(student_list)
#             print(f"平均数是{avg}")
#     elif choice=="4":
#         with open("records.txt","a",encoding="utf-8")as f:
#             for i in student_list:
#                 f.write(f"{i.name},{i.score}\n")
#             print("保存成功")
#             break
        
class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score  # 这里有一个拼写/属性bug

student_list = []

while True:
    print("\n1.录入 2.查看 3.平均分 4.保存并退出")
    choice = input("请输入选择:")

    if choice == "1":
        name = input("请输入姓名:")
        try:
            score = int(input("请输入分数:"))
            stu = Student(name, score)
            student_list.append(stu)
            print("录入成功")
        except ValueError:
            print("请输入数字")

    elif choice == "2":
        if len(student_list) == 0:
            print("暂无数据")
        else:
            for i in student_list:
                print(f"姓名:{i.name},分数:{i.score}") # 这里会报错

    elif choice == "3":
        if len(student_list) > 0:
            total = 0
            for i in student_list:
                total += i.score # 这里也会报错
            avg = total / len(student_list)
            print(f"平均分:{avg}")
        else:
            print("无数据")

    elif choice == "4":
        with open("records.txt", "w", encoding="utf-8") as f: # 这里的模式有致命问题
            for i in student_list:
                f.write(f"{i.name},{i.score}\n")
            print("退出成功")
            break