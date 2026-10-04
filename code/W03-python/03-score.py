i=int(input("请输入成绩0-100:"))
if i<0 or i>100:
    print("输入出错,要处理")
elif i>=90:
    print("优秀")
elif i>=60:
    print("及格")
else:
    print("不及格")