# 用 random.randint(1, 100) 生成一个答案
# 循环让用户猜
# 猜大了提示"大了"，猜小了提示"小了"
# 猜对了提示"猜对了"，结束
# 记录猜了几次，结束时告诉用户
import random
score=random.randint(1,100)
count=0
while True:
    total=int(input("请输入1-100之间的数字:"))
    if total<1 or total>100:
        print("输入无效,请输入1-100之间的数字")
        continue
    count+=1
    if total>score:
        print("大了")
    elif total<score:
        print("小了")
    else:
        print("猜对了")
        break
print(f"一共猜了{count}次")
