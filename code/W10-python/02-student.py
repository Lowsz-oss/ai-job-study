# 题目：
# 写一个 Student（学生）类。
# 要求：
# 用 __init__ 初始化两个属性：name（姓名）和 score（分数）。
# 写一个方法 show，打印：学生：xxx，分数：xxx。
# 写一个方法 is_pass，如果分数大于等于 60，返回 True，否则返回 False。
# 在类外面造两个学生对象：
# 第一个："小明"，85 分。打印信息，并打印 是否及格：True。
# 第二个："小红"，59 分。打印信息，并打印 是否及格：False。
# 文件： code/W10-python/02-student.py
# 提示：
# is_pass 方法里，用 if self.score >= 60: return True。
# 打印是否及格时，调用 print(s1.is_pass())。
# class Student:
#     def __init__(num,name,score):
#         num.name=name
#         num.score=score
#     def show(num):
#         print(f"学生：{num.name},分数：{num.score}")
#     def is_pass(num):
#         if num.score>=60:
#             return True
#         else:
#             return False
# c1=Student("小明",60)
# c1.show()
# print("是否及格",c1.is_pass())
# c2=Student("小红",59)
# c2.show()
# print("是否及格",c2.is_pass())
# 题目：图书管理类
# 用到：class、__init__、self、方法、列表、for 循环
# 要求：
# 写一个 Book 类，初始化两个属性：title（书名）和 author（作者）。
# 写一个方法 show，打印：《书名》 作者：作者。
# 写一个 Library 类，代表图书馆：
# 初始化时，有一个空列表 books = []。
# 写一个 add_book(self, book) 方法，把书加进列表。
# 写一个 show_all(self) 方法，遍历列表，调用每本书的 show 方法。
# 在类外面测试：
# 创建两本书：《三体》 刘慈欣，《活着》 余华。
# 创建图书馆 lib。
# 把两本书加进去。
# 调用 lib.show_all()。
# 期望输出：
# text
# 《三体》 作者：刘慈欣
# 《活着》 作者：余华
# 文件： code/W10-python/03-library.py
# 提示（拆解逻辑）：
# 定义 Book 类：__init__ 接收 title 和 author。show 打印信息。
# 定义 Library 类：__init__ 里写 self.books = []。add_book 里用 self.books.append(book)。show_all 里用 for b in self.books: b.show()。
# 外面调用：创建对象，加书，展示。
class Book:
    def __init__(book,title,author):
        book.title=title
        book.author=author
    def show(book):
        print(f"书名：{book.title},作者：{book.author}")
class Library:
    def __init__(self):
        self.books=[]
    def add_book(self,book):
        self.books.append(book)
    def show_all(self):
        for b in self.books:
            b.show()
c1=Book("《三体》","刘慈欣")
c1.show()
c2=Book("《活着》","余华")
c2.show()
lib=Library()
lib.add_book(c1)
lib.add_book(c2)
lib.show_all()
