# 题目：通讯录类（面向对象版）
# 用到：class、__init__、self、字典、for 循环、if 判断
# 要求：
# 写一个 Contact 类：
# __init__ 接收 name（姓名）和 phone（电话）。
# 写一个 show 方法，打印：姓名：xxx，电话：xxx。
# 写一个 PhoneBook 类：
# __init__ 里建一个空字典 self.contacts = {}（键是姓名，值是 Contact 对象）。
# add_contact(self, contact)：把 contact.name 作为键，contact 对象本身作为值，存进字典。如果名字已存在，提示“联系人已存在”。
# show_all(self)：遍历字典，调用每个对象的 show 方法。
# find_contact(self, name)：如果名字在字典里，调用该对象的 show；否则提示“查无此人”。
# 在类外面测试：
# 创建两个联系人：张三（138）、李四（139）。
# 创建电话本 book。
# 添加这两个联系人。
# 调用 show_all()。
# 查找 张三。
# 查找 王五。
# 期望输出：
# text
# --- 通讯录 ---
# 姓名：张三，电话：138
# 姓名：李四，电话：139
# 查找张三：
# 姓名：张三，电话：138
# 查找王五：
# 查无此人
# 提示（拆解）：
# PhoneBook 的 __init__ 里写 self.contacts = {}。
# add_contact 里，先判断 if contact.name in self.contacts:，在就提示已存在，不在就 self.contacts[contact.name] = contact。
# show_all 里，for c in self.contacts.values(): 然后 c.show()。
# find_contact 里，if name in self.contacts: 就 self.contacts[name].show()，否则提示查无此人。
# class Contact:
#     def __init__(self,name,phone):
#         self.name=name
#         self.phone=phone
#     def show(self):
#         print(f"姓名：{self.name},电话：{self.phone}")
# class Phonebook:
#     def __init__(self):
#         self.contacts={}
#     def add_contact(self,contact):
#         if contact.name in self.contacts:
#             print("联系人已存在") 
#         else:
#             self.contacts[contact.name]=contact
#     def show_all(self):
#         for i in self.contacts.values():
#             i.show()
#     def find_contact(self,name):
#         if name in self.contacts:
#             self.contacts[name].show()
#         else:
#             print("查无此人")
# c1 = Contact("张三", "138")   # 造 Contact 对象
# c2 = Contact("李四", "139")

# book = Phonebook()
# book.add_contact(c1)
# book.add_contact(c2)

# book.show_all()               # 加上 book.
# book.find_contact("张三")
# book.find_contact("王五")


