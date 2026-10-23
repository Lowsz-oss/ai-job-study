# 1. 定义一个 Book 类，属性有 title 和 author，方法有 show
# 2. 定义一个 Library 类，属性有 books 列表，方法有 add_book 和 show_all
# 3. 造两本书，放进图书馆，展示
# class Book:
#     def __init__(self,title,author):
#         self.title=title
#         self.author=author
#     def shows(self):
#         print(f"书名：{self.title},作者：{self.author}")
# class Library:
#     def __init__(self):
#         self.books=[]
#     def add_book(self,book):
#         self.books.append(book)
#     def show_all(self):
#         for i in self.books:
#             i.shows()
# c1=Book("三体","刘慈欣")
# c2=Book("活着","余华")
# lib=Library()
# lib.add_book(c1)
# lib.add_book(c2)
# lib.show_all()
# 题目：班级成绩管理
# 用到：class、__init__、self、列表、for、if、return
# 要求：
# 写一个 Student 类：
# __init__ 接收 name（姓名）和 score（分数）。
# 写一个 show 方法，打印：姓名：xxx，分数：xxx。
# 写一个 Classroom 类：
# __init__ 里建一个空列表 self.students = []。
# 写一个 add_student(self, student) 方法，把学生加到列表里。
# 写一个 show_all(self) 方法，遍历列表，调用每个学生的 show()。
# 写一个 get_average(self) 方法，计算并返回全班平均分：
# 如果班级是空的（len(self.students) == 0），直接返回 0（防止除以 0 报错）。
# 否则，用 for 循环累加所有学生的分数，除以人数返回。
# 在类外面测试：
# 创建三个学生：张三（85分）、李四（90分）、王五（75分）。
# 创建班级 class1。
# 把三个学生加进去。
# 调用 class1.show_all()。
# 打印 class1.get_average()。
# 期望输出：
# text
# 姓名：张三，分数：85
# 姓名：李四，分数：90
# 姓名：王五，分数：75
# 平均分：83.33333333333333
class Student:
    def __init__(self,name,score):
        self.name=name
        self.score=score
    def show(self):
        print(f"姓名：{self.name},分数：{self.score}")
class Classroom:
    def __init__(self):
        self.students=[]
    def add_student(self,student):
        self.students.append(student)
    def show_all(self):
        for i in self.students:
            i.show()
    def get_average(self):
        total=0
        if (len(self.students)==0):
            return 0
        else:
            for i in self.students:
                total+=i.score
        return total/len(self.students)
c1=Student("张三",85)
c2=Student("李四",90)
c3=Student("王五",75)
class1=Classroom()
class1.add_student(c1)
class1.add_student(c2)
class1.add_student(c3)
class1.show_all()
print(f"平均分是：{class1.get_average()}")
