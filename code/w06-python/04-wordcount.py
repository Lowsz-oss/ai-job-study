# 题目
# 统计一段文本里，每个词出现的次数，按次数从高到低输出。
# 要求
# 定义一段文本（字符串）
# 用 split() 拆成词列表
# 用字典统计每个词出现几次
# 按次数从高到低排序
# 输出格式：词 : 次数
# txt = "苹果 香蕉 苹果 橘子 香蕉 苹果"
# name=txt.split()
# counts={}
# for i in name:
#     if i in counts:
#         counts[i]+=1
#     else:
#         counts[i]=1
# names=sorted(counts.items(),key=lambda x:x[1],reverse=True)
# for i,counts in names:
#     print(i,":",counts)
# 统计一段文字里，每个字符出现的次数，按次数从高到低输出。
# text = "hello world"
# num={}
# for c in text:
#     if c in num:
#         num[c]+=1
#     else:
#         num[c]=1
# name=sorted(num.items(),key=lambda x:x[1],reverse=True)
# for c,num in name:
#     print(c,":",num)
# 第一题：统计数字
# 用到：for 遍历字符串、字典统计、sorted + lambda
# 题目：
# python
# text = "1 2 3 2 1 3 3 2 1"
# # 统计每个数字出现几次，按次数从高到低输出。
# # 期望输出：
# # text
# # 3 : 3
# # 1 : 3
# # 2 : 3
# # 注意： 数字之间有空格，所以是按空格拆词。
# score=text.split()
# scores={}
# for i in score:
#     if i in scores:
#         scores[i]+=1
#     else:
#         scores[i]=1
# count=sorted(scores.items(),key=lambda x:x[1],reverse=True)
# for x,y in count:
#     print(x,":",y)
# # 第二题：统计字母
# # 用到：for 遍历字符串、字典统计、sorted + lambda
# # 题目：
# # python
# text = "aabbc"
# # 统计每个字母出现几次，按次数从高到低输出。
# # 期望输出：
# # text
# # a : 2
# # b : 2
# # c : 1
# # 注意： 这题没有空格，所以是按字符统计，不用 split()。
# total={}
# for i in text:
#     if i in total:
#         total[i]+=1
#     else:
#         total[i]=1
# count=sorted(total.items(),key=lambda x:x[1],reverse=True)
# for x,y in count:
#     print(x,":",y)
# 第一题：去重 + 排序
# 用到：set() 去重、sorted() 排序、list() 转列表

# 题目：

# python
# nums = [5, 3, 8, 3, 5, 1, 8, 2]
# # 要求：

# # 去重（去掉重复的）

# # 升序排序

# # 打印结果

# # 期望输出：

# # text
# # [1, 2, 3, 5, 8]
# # 提示：

# # set(nums) 去重，得到集合

# # sorted(...) 排序，返回列表
# name=list(set(nums))
# name.sort()
# print(name)
# # 第二题：字典查找
# # 用到：字典、in、.get()

# # 题目：

# # python
# person = {"name": "小明", "age": 20}
# # 要求：

# # 判断 "name" 在不在字典里，打印结果

# # 判断 "city" 在不在字典里，打印结果

# # 用 .get() 取 "city"，打印结果

# # 用 .get() 取 "name"，打印结果
# # 期望输出：
# # text
# # True
# # False
# # None
# # 小明
# print("name"in person)
# print("city"in person)
# print(person.get("city"))
# print(person.get("name"))
# 第一题：字典合并
# 用到：字典、for 遍历、items()、in

# 题目：

# python
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}
# 把 dict2 合并进 dict1：

# 键已存在 → 值相加

# 键不存在 → 直接加进去

# 期望输出：

# text
# {'a': 1, 'b': 5, 'c': 4}
# 提示：

# 遍历 dict2.items()，拿到键和值

# if key in dict1: 判断键在不在

# 存在 → dict1[key] += value

# 不存在 → dict1[key] = value
for x,value in dict2.items():
    if x in dict1:
        dict1[x]+=value
    else:
        dict1[x]=value
print(dict1)
# 第二题：集合运算
# 用到：集合、&、|、-

# 题目：

# python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
# 输出：

# 两个集合的交集（都有的）

# 两个集合的并集（合起来去重）

# 在 a 里但不在 b 里的

# 期望输出：

# text
# {3, 4}
# {1, 2, 3, 4, 5, 6}
# {1, 2}
# 提示：

# 交集：a & b

# 并集：a | b

# 差集：a - b

# 规则
# 两题都做，都跑，都贴输出。

# 每题单独文件。

# 卡住带三样问我。

# 只用到学过的知识。
print(a&b)
print(a|b)
print(a-b)