# 第一题：打印偶数
# 要求：
# 用 for 循环，打印 1 到 20 之间的所有偶数。
# 输出应该是：
# 2
# 4
# 6
# 8
# 10
# 12
# 14
# 16
# 18
# 20
# 用到的知识： for、range、if、%（取余）。
# 提示： % 是取余运算。5 % 2 得 1，4 % 2 得 0。偶数除以 2 余 0。
# 如果你没用过 %，告诉我，我先讲。
# for i in range(1,21):
#     if i%2==0:
#         print(i)
# 第二题：求和
# 要求：
# 用 while 循环，计算 1 到 100 的和，输出结果。
# 输出应该是：
# 5050
# 用到的知识： while、变量累加。
# 提示： 需要一个变量存累加结果，初始值 0。
# total=0
# i=1
# while True:
#     if i>100:
#         break
#     total+=i
#     i+=1
# print(total)
# 综合题一：简易计算器（补 02-calc.py 完整版）
# 要求：
# 输入第一个数
# 输入运算符（+ - * /）
# 输入第二个数
# 根据运算符输出结果
# 如果运算符不是 + - * /，提示“不支持的运算符”
# 如果除数为 0，提示“除数不能为 0”
# 用到的知识： input()、float()、if / elif / else、or
# 这一题正好还你 W01 的欠账。
# x=float(input("请输入第一个数:"))
# s=input("+-*/")
# y=float(input("请输入第二个数:"))
# if s=="+":
#     print("结果为",x+y)
# elif s=="-":
#     print("结果为",x-y)
# elif s=="*":
#     print("结果为",x*y)
# elif s=="/":
#     if y==0:
#         print("除数不能为0")
#     else:
#         print("结果为:",x/y)
# else:
#     print("不支持的运算符")
# 综合题二：累加器（用 for 和 while 各写一遍）
# 要求：
# 输入一个整数 n
# 计算 1 到 n 的和
# 先用 for 写一遍，再用 while 写一遍
# 两个文件，输出结果应该一样
# 测试：
# 输入 5 → 期望 15（1+2+3+4+5）
# 输入 100 → 期望 5050
# 用到的知识： for、while、range、input()、int()
# n=int(input("请输入一个整数:"))
# total=0
# i=1
# while i<=n:
#     total+=i
#     i+=1
# print(total)
# n=int(input("请输入一个整数:"))
# total=0
# for i in range(1,n+1):
#     total+=i
# print(total)
# 综合题三：密码验证（带次数限制）
# 要求：
# 预设密码是 "123456"（写死在代码里）
# 让用户输入密码
# 最多让用户输入 3 次
# 输入正确 → 提示“登录成功”，退出
# 3 次都错 → 提示“账户锁定”
# 输出示例：
# 请输入密码：abc
# 密码错误，还剩2次
# 请输入密码：def
# 密码错误，还剩1次
# 请输入密码：123456
# 登录成功
# 用到的知识： while、if、break、变量计数
# 这题是猜数字游戏的变体，考你对 while + break + 计数的掌握。
# n="123456"
# count=0
# scc=False
# while count<3:
#     put=input("请输入密码:")
#     count+=1
#     if put==n:
#         print("登录成功")
#         scc=True
#         break
#     else:
#         print("密码错误")
# if not scc:
#     print("账户锁定")
# 题目：验证码验证
# 场景：
# 用户登录时，系统发送一个验证码 "8888"。用户最多输入 3 次验证码。
# 输对 → 提示“验证成功”
# 3 次都错 → 提示“验失败，请稍后重试”
# 要求
# 预设验证码写死在代码里："8888"
# 最多让用户输入 3 次
# 输对 → 提示“验证成功”，退出
# 3 次都错 → 提示“验证失败，请稍后重试”
# 每次输错，提示“验证码错误，还剩 X 次”
# score="8888"
# count=0
# us=False
# while count<3:
#     scores=input("请输入验证码:")
#     count+=1
#     if scores==score:
#         print("验证成功")
#         us=True
#         break
#     else:
#         print(f"验证码错误,还剩{3-count}")
# if not us:
#     print("验证失败，请稍后重试")
# score="8888"
# count=0
# for i in range(3):
#     name=input("请输入验证码:")
#     count+=1
#     if score==name:
#         print("验证成功")
#         break
#     else:
#         print(f"验证码错误还剩{3-count}")
# else:
#     print("验证失败，请稍后重试")
# 综合题四：九九乘法表（进阶）
# 要求：
# 输出九九乘法表，格式：
# text
# 1*1=1
# 1*2=2 2*2=4
# 1*3=3 2*3=6 3*3=9
# ...
# 用到的知识： for 嵌套、range、print 的 end=
for x in range(1,10):
    for y in range(1,x+1):
        print(f"{y}*{x}={y*x}",end="  ")
    print()