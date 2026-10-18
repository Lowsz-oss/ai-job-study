# 任务：把“统计次数”这部分，封装成一个函数。

# 要求
# 写一个函数 count_words(text)：

# 参数：text（一段文本）

# 返回：一个字典，键是词，值是次数

# 然后外面调用：

# python
# txt = "苹果 香蕉 苹果 橘子 香蕉 苹果"
# counts = count_words(txt)
# print(counts)
# 期望输出：

# text
# {'苹果': 3, '香蕉': 2, '橘子': 1}
# 提示
# 函数里做三件事：

# split() 拆词

# 循环统计

# return counts
# words=txt.split()
# counts={}
# for i in words:
#     if i in counts:
#         counts[i]+=1
#     else:
#         counts[i]=1
# retult=sorted(counts.values(),key=lambda x:x[1],reverse=True)
# for words,counts in retult:
#     print(words,":",counts)
# def counts_words(text):
#     words=text.split()
#     counts={}
#     for i in words:
#         if i in counts:
#             counts[i]+=1
#         else:
#             counts[i]=1
#     return counts
# txt = "苹果 香蕉 苹果 橘子 香蕉 苹果"
# retult=counts_words(txt)
# result=sorted(retult.items(),key=lambda x:x[1],reverse=True)
# for k,v in result:
#     print(k,":",v)
# 第一题：计算圆的面积和周长
# 用到：def、参数、return、多返回值
# 题目：
# 写一个函数 circle(r)，接收半径，返回面积和周长。
# 公式：
# 面积 = 3.14 × r × r
# 周长 = 2 × 3.14 × r
# 要求：
# 用 return 返回两个值（会自动打包成元组）
# 调用函数，拆包接收
# 打印结果
# 测试：
# python
# area, perimeter = circle(5)
# print("面积：", area)
# print("周长：", perimeter)
# 期望：
# text
# 面积： 78.5
# 周长： 31.400000000000002
# (注：浮点数精度可能导致结尾有微小误差，只要数值对即可)
# def circle(r):
#     area=3.14*r*r
#     perimeter=2*3.14*r
#     return area,perimeter
# area,perimeter=circle(5)
# print("面积:",area)
# print("周长:",perimeter)
# # 第二题：判断闰年
# # 用到：def、参数、if/elif/else、return
# # 题目：
# # 写一个函数 is_leap_year(year)，判断是不是闰年。
# # 规则：
# # 能被 4 整除，且不能被 100 整除 → 是闰年
# # 能被 400 整除 → 是闰年
# # 其他 → 不是闰年
# # 要求：
# # 返回 True 或 False
# # 提示：用 % 判断整除，用 and / or 组合条件
# # 测试：
# # python
# # print(is_leap_year(2024))    # True
# # print(is_leap_year(1900))    # False
# # print(is_leap_year(2000))    # True
# # print(is_leap_year(2023))    # False
# def is_leap_year(year):
#     if year%4==0 and year%100!=0:
#         return True
#     elif year%400==0:
#         return True
#     else:
#         return False
# print(is_leap_year(2024))
# print(is_leap_year(1900))
# print(is_leap_year(2000))
# print(is_leap_year(2023))
# 第一题：列表求和函数
# 用到：def、参数、for、return
# 题目：
# 写一个函数 sum_list(nums)，接收一个数字列表，返回它们的和。
# 要求：
# 不许用 sum()，用 for 循环自己加
# 如果列表是空的，返回 0
# 测试：
# python
# print(sum_list([1, 2, 3, 4, 5]))    # 15
# print(sum_list([10, 20, 30]))       # 60
# print(sum_list([]))                 # 0
def sum_list(nums):
    total=0
    for i in nums:
        total+=i
    return total
print(sum_list([1,2,3,4,5]))
print(sum_list([10,20,30]))
print(sum_list([]))    