# # 复习关卡 1：类与对象基础（专治拼写、self 乱用和属性修改）
# # 题目：
# # 写一个 Player 类（玩家），属性有 name（名字）和 hp（血量，初始 100）。
# # 写一个 hurt(self, damage) 方法（受到伤害）：
# # 如果 damage <= 0，打印 "伤害值不能小于等于0"。
# # 否则，扣血 self.hp -= damage。
# # 如果扣完血 self.hp <= 0，强制把血量变为 0，并打印 "[名字]阵亡"。
# # 否则，打印剩余血量。
# # 测试：
# # python
# # p = Player("亚瑟")
# # p.hurt(30)
# # p.hurt(80)
# class Player:
#     def __init__(self,name,hp=100):
#         self.name=name
#         self.hp=hp
#     def hurt(self,damage):
#         if damage<=0:
#             print("伤害值不能小于0")
#             return 
#         self.hp-=damage
#         if self.hp<=0:
#             self.hp=0
#             print(f"{self.name}阵亡")
#         else:
#             print(f"{self.name}受到伤害{damage},剩余血量{self.hp}")
# p=Player("亚瑟")
# p.hurt(30)
# p.hurt(80)
# # 复习关卡 2：对象放进列表与遍历（专治“属性找错对象”和 __dict__）
# # 题目：
# # 写一个 Hero 类，属性有 name（名字）和 level（等级）。
# # 写一个 Guild 类（公会）：
# # 初始化空列表 self.heroes = []。
# # 写一个 join(self, hero) 方法加英雄。
# # 写一个 to_dict(self) 方法（重点考你）：
# # 遍历 self.heroes，把每个英雄用 .__dict__ 变成字典。
# # 存进一个新列表，最后返回 {"heroes": 新列表}。
# # 测试：
# # python
# # g = Guild()
# # g.join(Hero("亚瑟", 10))
# # g.join(Hero("安其拉", 8))
# # print(g.to_dict())
# class Hero:
#     def __init__(self,name,level):
#         self.name=name
#         self.level=level
# class Guild:
#     def __init__(self):
#         self.heroes=[]
#     def join(self,heroes):
#         self.heroes.append(heroes)
#     def to_dict(self):
#         list_dict=[]
#         for i in self.heroes:
#             list_dict.append(i.__dict__)
#         return {"heroes":list_dict}
# g=Guild()
# g.join(Hero("亚瑟",10))
# g.join(Hero("安其拉",8))
# print(g.to_dict())
# # 复习关卡 3：在列表里找对象并修改（专治“找不到乱喊”和缩进错位）
# # 题目：
# # 写一个 Employee 类，属性有 name 和 salary。
# # 写一个 Company 类：
# # 初始化空列表 self.staff = []。
# # 写一个 hire(self, emp) 方法加员工
# # 写一个 raise_salary(self, emp_name, amount) 方法（加薪）：
# # 遍历 self.staff，找名字匹配的员工。
# # 如果找到了，给该员工加薪 i.salary += amount，打印新工资，然后立刻 break。
# # 循环结束后（注意缩进！），如果都没找到，打印 "查无此人"。
# # 测试：
# # python
# # c = Company()
# # c.hire(Employee("张三", 5000))
# # c.hire(Employee("李四", 6000))
# # c.raise_salary("李四", 1000)
# # c.raise_salary("王五", 1000)
# # 这三道题，把你最痛的 self 混淆、找不到乱喊、循环 break、__dict__ 打包全考了一遍。
# # 你现在开始写第一关，写完直接贴代码和输出。错了我直接给你指出来，没跑通不许写下一关！开始。
# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

# class Company:
#     def __init__(self):
#         self.staff = []

#     def hire(self, emp):
#         self.staff.append(emp)

#     def raise_salary(self, emp_name, amount):
#         found = False                       # 1. 循环外初始化，默认没找到
#         for i in self.staff:                # 2. 遍历员工
#             if i.name == emp_name:          # 3. 判断名字是否匹配
#                 i.salary += amount          # 4. 给该员工加薪
#                 print(f"{i.name}加薪了，现在的工资是:{i.salary}")
#                 found = True                # 5. 找到了
#                 break                       # 6. 找到了立刻退出循环
        
#         if not found:                       # 7. 循环结束还没找到
#             print("查无此人")

# # 测试（看清楚，这里是 raise_salary）
# c = Company()
# c.hire(Employee("张三", 5000))
# c.hire(Employee("李四", 6000))
# c.raise_salary("李四", 1000)   # 找李四，加 1000
# c.raise_salary("王五", 1000)   # 找王五，找不到
# 题目：学校管理系统（综合大考）
# 要求：
# 写一个 Student 类：
# 属性：name（名字）、age（年龄）。
# 方法 show(self)：打印 学生：xxx，年龄：xxx。
# 写一个 School 类：
# 初始化：空列表 self.students = []。
# 方法 add_student(self, student)：把学生加进学校。
# 方法 show_all(self)：遍历打印所有学生。
# 方法 find_student(self, target_name)：
# 遍历学生列表，找名字等于 target_name 的学生。
# 如果找到了，返回那个学生对象，并立刻 break（或者 return）。
# 如果找遍了都没找到，返回 None。
# 方法 to_dict(self)：
# 把学校里的所有学生，转成一个大字典并返回。
# 格式必须是：{"students": [{"name": "张三", "age": 18}, ...]}。
# 外部测试代码（你直接复制到文件底部）：
# python
# # 测试代码
# s = School()
# s.add_student(Student("张三", 18))
# s.add_student(Student("李四", 20))
# # 测试 1：查看所有
# print("--- 所有学生 ---")
# s.show_all()
# # 测试 2：找张三
# print("--- 查找张三 ---")
# zhangsan = s.find_student("张三")
# if zhangsan:
#     zhangsan.show()
# # 测试 3：找王五
# print("--- 查找王五 ---")
# wangwu = s.find_student("王五")
# print("王五的结果：", wangwu)
# # 测试 4：打包成字典
# print("--- 打包成字典 ---")
# print(s.to_dict())
# class Student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def show(self):
#         print(f"学生:{self.name},年龄:{self.age}")
# class School:
#     def __init__(self):
#         self.students=[]
#     def add_student(self,student):
#         self.students.append(student)
#     def show_all(self):
#         for i in self.students:
#             i.show()
#     def find_student(self,target_name):
#         for i in self.students:
        
#             if i.name==target_name:
#                 return i
#         return None
#     def to_dict(self):
#         list_dict=[]
#         for i in self.students:
#             list_dict.append(i.__dict__)
#         return {"students":list_dict}
# s=School()
# s.add_student(Student("张三", 18))
# s.add_student(Student("李四", 20))
# # 测试 1：查看所有
# print("--- 所有学生 ---")
# s.show_all()
# # 测试 2：找张三
# print("--- 查找张三 ---")
# zhangsan = s.find_student("张三")
# if zhangsan:
#     zhangsan.show()
# # 测试 3：找王五
# print("--- 查找王五 ---")
# wangwu = s.find_student("王五")
# print("王五的结果：", wangwu)
# # 测试 4：打包成字典
# print("--- 打包成字典 ---")
# print(s.to_dict())
# 🎯 靶向题 1：图书管理系统（专治“在列表里找并修改对象”）
# 题目要求：
# 写一个 Book 类（属性：title书名、price价格）。
# 写一个 Library 类（图书馆）：
# 初始化空列表 self.books = []。
# add_book(self, book)：把书加进图书馆。
# update_price(self, target_title, new_price)：
# 遍历所有书。
# 如果某本书的名字 == target_title，就把它的价格改成 new_price，并打印 "《书名》价格已更新为：xxx"，然后立刻 break。
# 如果循环走完了都没找到（注意缩进），打印 "查无此书"。
# 测试代码（直接复制到底部）：
# python
# lib = Library()
# lib.add_book(Book("三体", 30))
# lib.add_book(Book("活着", 40))
# lib.update_price("三体", 50)    # 期望：更新成功
# lib.update_price("红楼梦", 60)  # 期望：查无此书
class Book:
    def __init__(self,title,price):
        self.title=title
        self.price=price
class Library:
    def __init__(self):
        self.books=[]
    def add_book(self,book):
        self.books.append(book)
    def update_price(self,target_title,new_price):
        for i in self.books:
            if i.title==target_title:
                i.price=new_price
                print(f"{i.title}价格已更新为:{new_price}")
                break
        else:
            print("查无此书")
lib=Library()
lib.add_book(Book("三体", 30))
lib.add_book(Book("活着", 40))
lib.update_price("三体", 50)    # 期望：更新成功
lib.update_price("红楼梦", 60)  # 期望：查无此书
# 🎯 靶向题 2：班级打分系统（专治“__dict__ 打包”和“条件查找”）
# 题目要求：
# 写一个 Student 类（属性：name名字、score分数）。
# 写一个 Classroom 类（教室）：
# 初始化空列表 self.students = []。
# add_student(self, student)：加学生。
# get_passed_students(self)：
# 遍历所有学生，找出分数 >= 60 的人。
# 把及格的人打包成一个新列表并返回（返回值里放的是学生对象，不是字典）。如果没一个人及格，返回空列表 []。
# to_dict(self)：
# 把所有学生打包成字典，格式为 {"class": [{"name":"张三", "score":80}, ...]} 并返回。
# 测试代码（直接复制到底部）：
# python
# room = Classroom()
# room.add_student(Student("张三", 80))
# room.add_student(Student("李四", 50))
# room.add_student(Student("王五", 90))
# passed = room.get_passed_students()
# print("及格人数：", len(passed))
# for s in passed:
#     print(f"及格者：{s.name}")
# print(room.to_dict())
# 你的任务
# 新建两个文件（比如 w10_1.py 和 w10_2.py），把这两道题写出来跑通。
# 注意：
# 不许查昨天的代码。
# 不要再犯“循环里乱 return”的错。
# 写错直接贴报错给我。
class Student:
    def __init__(self,name,score):
        self.name=name
        self.score=score
class Classroom:
    def __init__(self):
        self.students=[]
    def add_student(self,student):
        self.students.append(student)
    def get_passed_students(self):
        list_x=[]
        for i in self.students:
            if i.score>=60:
                list_x.append(i)
        return list_x
    def to_dict(self):
        dict_x=[]
        for i in self.students:
            dict_x.append(i.__dict__)
        return {"class":dict_x}
room = Classroom()
room.add_student(Student("张三", 80))
room.add_student(Student("李四", 50))
room.add_student(Student("王五", 90))
passed = room.get_passed_students()
print("及格人数：", len(passed))
for s in passed:
    print(f"及格者：{s.name}")
print(room.to_dict())

