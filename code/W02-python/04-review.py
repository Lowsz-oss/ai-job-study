# 复习题二：W02 类型转换
# 用到：input()、int()、float()、print()

# 题目：

# 输入商品单价和数量，输出总价。

# 示例：

# text
# 请输入单价：9.9
# 请输入数量：3
# 总价：29.7
# 要求：

# 单价用 float() 转

# 数量用 int() 转

# 总价 = 单价 × 数量
money=float(input("请输入单价:"))
score=float(input("请输入数量:"))
print(f"总价:{money*score}")