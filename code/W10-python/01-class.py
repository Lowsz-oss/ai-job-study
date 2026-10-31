# class Contact:
#     def __init__(seif,name,phone):
#         seif.name=name
#         seif.phone=phone
#     def show(seif):
#             print(f"姓名：{seif.name},电话：{seif.phone}")
# c1=Contact("张三","1389237894")
# c1.show()
# c2=Contact("李四","1893847894")
# c2.show()
# class Book:
#     def __init__(self,name,tlite):
#         self.name=name
#         self.tlite=tlite
#     def show(self):
#         print(f"《{self.name}》,作者:{self.tlite}")
# books=[]
# books.append(Book("活着","余华"))
# books.append(Book("平凡的人生","余华"))
# books.append(Book("人性的弱点","卡耐基"))
# for i in books:
#     i.show()
# 题目：写一个宠物店管理系统
# 要求：
# 写一个 Pet 类，包含两个属性：name（名字）和 type（品种）。
# 给 Pet 类写一个方法 show，打印：宠物：小黑，品种：狗。
# 写一个 PetShop 类，初始化时有一个空列表 self.pets = []。
# 给 PetShop 写一个方法 add_pet(self, pet)，把宠物加进列表。
# 给 PetShop 写一个方法 show_all(self)，遍历列表，调用每个宠物的 show()。
# 在外面测试：
# 创建三个宠物：小黑（狗）、小白（猫）、小黄（鸟）。
# 创建宠物店 shop = PetShop()
# 把三只宠物加进去。
# 调用 shop.show_all()。
# 期望输出：
# text
# 宠物：小黑，品种：狗
# 宠物：小白，品种：猫
# 宠物：小黄，品种：鸟
class Pet:
    def __init__(self,name,type):
        self.name=name
        self.type=type
    def show(self):
        print(f"宠物:{self.name},品种:{self.type}")
class PetShop:
    def __init__(self):
        self.pets=[]
    def add_pet(self,pet):
        self.pets.append(pet)
    def show_all(self):
        for i in self.pets:
            i.show()
b1=Pet("小黑","狗")
b2=Pet("小白","猫")
b3=Pet("小黄","鸟")
shop=PetShop()
shop.add_pet(b1)
shop.add_pet(b2)
shop.add_pet(b3)
shop.show_all()