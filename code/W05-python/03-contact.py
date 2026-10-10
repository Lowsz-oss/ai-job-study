# 通讯录要求
# 用一个列表存联系人
# 能添加联系人
# 能删除联系人
# 能查询联系人
# 能显示所有联系人
# 用菜单让用户选操作
# 输出示例：
# text
# 1. 添加联系人
# 2. 删除联系人
# 3. 查询联系人
# 4. 显示所有
# 5. 退出
# 请选择：1
# 请输入姓名：张三
# 已添加
# 反复显示菜单，让用户选
# 用户选 1 → 添加，选 2 → 删除，选 3 → 查询，选 4 → 显示，选 5 → 退出
# 反复显示菜单 →用 while
# 判断用户选了哪个 → 用 if/elif/else
# 存联系人 → 用列表
# contacts=[]
# while True:
#     print("====通讯录====")
#     print("1,添加联系人")
#     print("2,删除联系人")
#     print("3,查询联系人")
#     print("4,显示所有")
#     print("5,退出")
#     point=input("请输入你的选择:")
#     if point=="1":
#         name=input("请输入姓名:")
#         contacts.append(name)
#         print("已添加")
#     elif point=="2":
#         name=input("请输入要删除的联系人:")
#         if name in contacts:
#             contacts.remove(name)
#             print("删除成功")
#         else:
#             print("删除失败")
#     elif point=="3":
#         name=input("请输入你要查询的联系人:")
#         if name in contacts:
#             print("查询成功")
#         else:
#             print("暂无此人")
#     elif point=="4":
#             print("所有联系人")
#             for i in contacts:
#                 print(i)
#     elif point=="5":
#         print("退出成功")
#         break
#     else:
#         print("输入无效,请输入1-5")
# 第一题：基础操作
# python
# fruits = ["苹果", "香蕉", "橘子"]
# # 要求：
# # 在末尾加 "西瓜"
# # 打印整个列表
# # 打印长度
# # 打印最后一个元素
# fruits.append("西瓜")
# print(fruits)
# print(len(fruits))
# print(fruits[-1])
# # 第二题：切片
# # python
# nums = [10, 20, 30, 40, 50, 60, 70, 80]
# # 要求：
# # 打印 [20, 30, 40]
# # 打印 [60, 70, 80]
# # 打印 [10, 20, 30]
# print(nums[1:4])
# print(nums[-3:])
# print(nums[:3])
# # 第三题：排序 + 遍历
# # python
# scores = [88, 95, 72, 100, 63]
# # # 要求：
# # # 升序排序，打印
# # # 降序排序，打印
# # # 遍历打印每个元素
# scores.sort()
# print(scores)
# scores.sort(reverse=True)
# print(scores)
# for i in scores:
#     print(i)
# 第四题：列表 vs 元组
# python
# nums = [1, 2, 3]
# nums[0] = 100
# print(nums)
# tup = (1, 2, 3)
# tup[0] = 100
# print(tup)
# # 要求：
# # 跑，贴输出和报错
# # 回答：为什么列表能改，元组不能改？
# 综合题一：成绩管理
# 要求：
# 用列表存成绩
# 让用户循环输入成绩，输入 -1 结束
# 结束后显示：
# 所有成绩
# 最高分
# 最低分
# 平均分
# 成绩个数
# 输出示例：
# text
# 请输入成绩（-1结束）：88
# 请输入成绩（-1结束）：95
# 请输入成绩（-1结束）：72
# 请输入成绩（-1结束）：-1
# 所有成绩：[88, 95, 72]
# 最高分：95
# 最低分：72
# 平均分：85.0
# 成绩个数：3
# 用到的知识： 列表、while、append、max、min、sum、len
# 提示：
# max(列表)：最大值
# min(列表)：最小值
# sum(列表)：总和
# len(列表)：个数
# 平均 = sum / len
# score=[]
# while True:
#     num=int(input("请输入成绩(-1结束):"))
#     if num==-1:
#         break
#     score.append(num)
# print("所有成绩:",score)
# print("最高分:",max(score))
# print("最低分:",min(score))
# print("平均分:",sum(score)/len(score))
# print("成绩个数:",len(score))
# 综合题二：去重
# 要求：
# 用一个列表存数字
# 输出去重后的列表
# 保持顺序（先出现的在前）
# 输入：
# python
# nums = [1, 3, 2, 3, 1, 5, 2, 4]
# 输出：
# text
# [1, 3, 2, 5, 4]
# 用到的知识： 列表、for、if、in、append
# 提示：
# 新建一个空列表 result = []
# 遍历原列表，如果元素不在 result 里，就加进去
# # if x not in result:
# nums=[1,3,2,3,1,5,2,4]
# result=[]
# for i in nums:
#     if i not in result:
#         result.append(i)
# print(result)
# 综合题三：元组 + 列表混合
# 要求：
# 用一个列表存多个元组，每个元组是 (姓名, 年龄)
# 遍历打印：姓名：张三，年龄：20
# 找出年龄最大的那个人
# 输入：
# python
# people = [("张三", 20), ("李四", 25), ("王五", 22)]
# 输出：
# text
# 姓名：张三，年龄：20
# 姓名：李四，年龄：25
# 姓名：王五，年龄：22
# 年龄最大的是：李四，25岁
# 用到的知识： 列表、元组、遍历、索引、max
# 提示：
# 遍历 people，每个元素是元组
# person[0] 是姓名，person[1] 是年龄
# 找最大年龄，可以用循环比较
people = [("张三", 20), ("李四", 25), ("王五", 22)]

# 第一问：遍历打印
for person in people:
    print(f"姓名：{person[0]}，年龄：{person[1]}")

# 第二问：找年龄最大（不用 max，用循环比较）
oldest = people[0]

for person in people:
    if person[1] > oldest[1]:
        oldest = person

print(f"年龄最大的是：{oldest[0]}，{oldest[1]}岁")