# 测试题 1：循环 + 条件 + 函数（防 W03/W04/W07 遗忘）
# 题目：
# 写一个函数 count_even(nums)。
# 接收一个列表 nums，比如 [1, 2, 3, 4, 5, 6]。
# 统计里面有几个偶数，并返回偶数的个数。
# 要求：不用 sum，自己用 for 和 % 写。
def count_even(nums):
    count=0
    for i in nums:
        if i%2==0:
            count+=1
    return count
print(f"偶数的个数是：{count_even([1,2,3,4,5,6])}")
# # 测试题 2：文件读写 + 字符串处理 + 异常（防 W08/W09 遗忘）
# # 题目：
# # 写一段代码，把字符串 "apple,banana,orange" 存入 fruits.txt（用逗号分隔）。
# # 存完后，读取该文件。
# # 把读出来的内容按逗号 split() 切割成列表。
# # 打印列表
# # 要求：必须用 with open，并且故意不加 try/except，看看文件存在时能否正常跑通。
with open("fruits.txt","w",encoding="utf-8")as f:
    f.write("apple,banana,orange")
with open("fruits.txt","r",encoding="utf-8")as f:
    x=f.read()
y=x.split(",")
print(y)
# 测试题 3：类与对象 + 字典打包（防 W10 遗忘，你的重灾区）
# 题目：
# 写一个 Phone 类，属性有 brand（品牌）、price（价格）。
# 写一个 PhoneShop 类：
# 初始化空列表 self.phones = []。
# 写 add_phone(self, phone) 方法加入手机。
# 写 to_dict(self) 方法：遍历所有手机，打包成格式为 {"shop": [{"brand": "苹果", "price": 5999}, ...]} 的字典并返回。
# 测试：造两手机（苹果 5999，华为 6999），加入商店，打印 to_dict()
class Phone:
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
class PhoneShop:
    def __init__(self):
        self.phones=[]
    def add_phone(self,phone):
        self.phones.append(phone)
    def to_dict(self):
        phone_list=[]
        for i in self.phones:
            phone_list.append(i.__dict__)
        return {"shop":phone_list}
show=PhoneShop()
show.add_phone(Phone("苹果",5999))
show.add_phone(Phone("华为",6999))
print(show.to_dict())

