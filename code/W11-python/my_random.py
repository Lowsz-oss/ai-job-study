# 第一题：自定义随机数模块
# 用到：import random、自定义模块、函数
# 题目：
# 新建一个文件 my_random.py。
# 在里面写一个函数 roll_dice()，功能是：返回 1 到 6 之间的随机整数（用 random.randint(1, 6)）。
# 新建一个文件 main.py，导入你刚刚写的 my_random。
# 调用 my_random.roll_dice()，打印结果。
# 期望输出： 每次运行，输出一个 1 到 6 之间的整数。
import random
def roll_dice():
    return (random.randint(1,6))
