# W01 小实战题：写个加法器（复习变量与输出）
# 别去翻前面的代码，新建一个 review_w01.py，自己手敲：
# 题目要求：
# 定义两个变量 a = 10，b = 20。
# 计算它们的和，赋值给变量 result。
# 用 print 和 f-string 打印出一句话：10 + 20 的结果是: 30。
# (提示：f-string 是 print(f"xxx{变量}yyy"))
# a=10 
# b=20
# result=int(a+b)
# print(f"10+20的结果是:{result}")
# W02 实战题：BMI 计算器
# 在 code/ 下新建一个文件 review_w02.py。
# 题目要求：
# 让用户输入身高（米，比如 1.75）和体重（公斤，比如 65）。
# 必须用 float() 把输入转换成小数。
# 计算 BMI，公式是：体重 / (身高 * 身高)。
# 打印出结果，保留两位小数。
# 提示（W08 复习）：想保留两位小数，在 f-string 里写 {bmi:.2f}
# 写完后运行，在终端里输入 1.75 和 65，把代码和终端输出一起贴过来。
x=float(input("请输入你的身高:"))
y=float(input("请输入你的体重:"))
bmi=y/(x*x)
# 进入 W03：条件语句与逻辑运算
# W03 的核心是：if / elif / else、and / or / not，以及边界值的处理。
# 实战题：BMI 健康等级判断
# 接着上面的 BMI 算，写一个条件判断，打印出健康等级：
# BMI < 18.5：偏瘦
# 18.5 <= BMI < 24：正常
# 24 <= BMI < 28：偏胖
# BMI >= 28：肥胖
# 要求：
# 不要重新写身高体重了，直接拿你算出来的 bmi 变量（或者写死一个 bmi = 17.09 方便测试），用 if / elif / else 判断并打印出等级。

if bmi<18.5:
    print("偏廋")
elif bmi<=18.5 and bmi<24:
    print("正常") 
elif bmi<=bmi and bmi<28:
    print("偏胖")
else:
    print("肥胖")