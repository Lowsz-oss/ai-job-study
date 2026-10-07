# i=1
# while i<=10:
#     print(i)
#     i+=1
# 题目：

# 用 while 循环，计算 1 到 5 的和。
# i=1
# total=0
# while i<=5:
#     total+=i
#     i+=1
# print(total)
# 这是你错过的点。 题目：

# 输入一个成绩（0–100），判断等级：

# 90 及以上：优秀

# 60–89：及格

# 60 以下：不及格

# 超出 0–100：提示“成绩无效”
# n=int(input("请输入一个成绩0-100:"))
# if n<0 or n>100:
#     print("超出0-100,成绩无效")
# elif n>=90:
#     print("优秀")
# elif n>=60:
#     print("及格")
# else:
#     print("不及格")
# 题目：

# 预设密码 "123456"，用户输入，最多 3 次。输对提示“登录成功”，3 次都错提示“账户锁定”。

# 要求：

# 用 while + break + 计数

# 跑，测试三种情况：

# 第一次就输对

# 第三次输对

# 三次都错

# 贴代码和三种情况的输出
password = "123456"
count = 0
success = False

while count < 3:
    guess = input("请输入密码：")
    count += 1
    if guess==password:
        print("登录成功")
        success=True
        break
    else:
        print("密码错误")
if not success:
    print("账户锁定")

    # 这里你自己写：
    # 如果 guess == password:
    #     提示登录成功，success = True，break
    # 否则:
    #     提示密码错误

# 这里你自己写：
# 如果 not success:
#     提示账户锁定