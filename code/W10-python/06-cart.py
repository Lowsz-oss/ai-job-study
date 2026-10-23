# 题目：简易购物车
# 用到：class、__init__、self、列表、for、if、return
# 要求
# 写一个 Product 类：
# __init__ 接收 name（商品名）和 price（单价）。
# 写一个 show 方法，打印：商品：xxx，单价：xxx。
# 写一个 ShoppingCart 类：
# __init__ 里建一个空列表 self.items = []
# 写一个 add_item(self, product) 方法，把商品加进列表。
# 写一个 show_cart(self) 方法，遍历列表，调用每个商品的 show()。
# 写一个 get_total(self) 方法，计算并返回购物车总价：
# 如果购物车是空的，直接返回 0。
# 否则，用 for 循环累加单价，返回总价。
# 在类外面测试：
# 创建三个商品：苹果（5.5）、香蕉（3.2）、牛奶（12.0）。
# 创建购物车 cart。
# 把三个商品加进去。
# 调用 cart.show_cart()
# 打印 cart.get_total()。
# 期望输出：
# text
# 商品：苹果，单价：5.5
# 商品：香蕉，单价：3.2
# 商品：牛奶，单价：12.0
# 总价：20.7
class Product:
    def __init__(self,name,price):
        self.name=name
        self.price=price
    def show(self):
        print(f"商品：{self.name},单价：{self.price}")
class ShoppingCart:
    def __init__(self):
        self.items=[]
    def add_item(self,product):
        self.items.append(product)
    def show_cart(self):
        for i in self.items:
            i.show()
    def get_total(self):
        total=0
        if len(self.items)=="":
            return 0
        else:
            for i in self.items:
                total+=i.price
            return total
x1=Product("苹果",5.5)
x2=Product("香蕉",3.2)
x3=Product("牛奶",12.0)
cart=ShoppingCart()
cart.add_item(x1)
cart.add_item(x2)
cart.add_item(x3)
cart.show_cart()
print(f"总价：{cart.get_total()}")
