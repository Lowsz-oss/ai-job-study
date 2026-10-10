# 循环输入数字，输入 0 结束，输出所有数字的和。

# 示例：

# text
# 请输入数字（0结束）：5
# 请输入数字（0结束）：10
# 请输入数字（0结束）：3
# 请输入数字（0结束）：0
# 总和：18
# 提示：

# while True

# 输入 0 时 break

# 用一个变量累加

# # 写，跑，贴代码和输出。

# total=0
# while True:
#     score=int(input("请输入数字(输入0结束):"))
#     if score==0:
#         break
#     total+=score
# print(f"总和:{total}")
# 第一题：求平均值
# 用到：while True、break、累加、计数

# 题目：

# 循环输入数字，输入 0 结束。结束后输出所有数字的和和平均值。

# 示例：

# text
# 请输入数字（0结束）：10
# 请输入数字（0结束）：20
# 请输入数字（0结束）：30
# 请输入数字（0结束）：0
# 总和：60
# 平均值：20.0
# 提示：

# 需要两个变量：total（和）、count（个数）

# 输入不为 0 时，total += score、count += 1

# 平均值 = total / count
total=0
count=0
while True:
    score=int(input("请输入数字(0结束):"))
    if score==0:
        break
    total+=score
    count+=1
print(f"总和:{total}")
print(f"平均值:{total/count}")
# # 第二题：找最大值
# # 用到：while True、break、比较
# # 题目：
# # 循环输入数字，输入 -1 结束。结束后输出所有数字里最大的那个。
# # 示例：
# # text
# # 请输入数字（-1结束）：5
# # 请输入数字（-1结束）：12
# # 请输入数字（-1结束）：8
# # 请输入数字（-1结束）：-1
# # 最大值：12
# # 提示：
# # 需要一个变量 max_num 存最大值
# # 第一个输入的数字，直接赋给 max_num
# # 后面的数字，和 max_num 比，更大就更新
# # 难点： 你不能一开始把 max_num 设成 0，因为如果全是负数，0 会比所有数都大。所以要用第一个输入的数字初始化。
# # 规则
# # 两题都做，都跑，都贴输出。
# # 文件放 code/W04-python/文件名自己定。
# # 卡住带三样问我。
# # 只用已学知识，没超纲。
# # 提醒
# # 第一题：count 从 0 开始，每输入一个有效数字加 1。
# # 第二题：第一个数字要特殊处理，不能一开始设 max_num = 0。
# # 先做第一题，跑，贴输出。
# nums=[]
# while True:
#     score=int(input("请输入数字(-1结束):"))
#     if score==-1:
#         break
#     nums.append(score)
# print(f"最大值:{max(nums)}")

    