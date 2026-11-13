# 题目：安全读取文件
# 写一个函数 safe_read(filename)。
# 要求：
# 接收一个文件名（字符串）。
# 尝试用 with open(filename, "r") as f: 读取文件内容。
# 如果文件存在，返回读到的内容。
# 如果文件不存在，捕获 FileNotFoundError，返回 "文件不存在"。
# 测试代码（你自己在文件里调用）：
# def safe_read(filename):
#     try:
#         with open(filename,"r")as f:
#             x=f.read()
#             return x
#     except FileNotFoundError:
#         return "文件不存在"
# # python
# print(safe_read("contacts.txt"))     # 你的通讯录文件，存在，会返回"张三\n李四\n"
# print(safe_read("no_such.txt"))     
# 第一题：安全追加笔记
# 用到：with、"a" 模式、try/except、ValueError
# 题目：
# 写一个函数 safe_append_note(note)。
# 要求：
# 接收一个字符串 note。
# 如果 note 是空的（空字符串 ""），抛出异常或直接返回 "笔记不能为空"。
# 如果 note 有内容，用 with open("notes.txt", "a") as f: 追加写入，并且在末尾加换行符 \n。
# 写入成功返回 "写入成功"。
# 测试：
# python
# print(safe_append_note("今天学了 with 语句"))  # 写入成功
# print(safe_append_note(""))                    # 笔记不能为空
def safe_append_note(note):
    if note=="":
        return "笔记不能为空"
    with open("notes.txt","a")as f:
        f.write(note+"\n")
    return "写入成功"
print(safe_append_note("今天学了with语句"))
print(safe_append_note(""))
# 第二题：读取数字并求和（防御性编程）
# 用到：with、"r"、try/except、ValueError、FileNotFoundError、循环
# 题目：
# 写一个函数 sum_numbers_from_file(filename)。
# 要求：
# 尝试读取文件，文件里每一行是一个数字（比如 "10\n20\nabc\n30\n"）。
# 遍历每一行，转成整数 int()。
# 如果遇到无法转换的行（比如 "abc"），捕获 ValueError，跳过该行，不中断程序。
# 如果文件不存在，捕获 FileNotFoundError，返回 "文件不存在"。
# 最后返回所有合法数字的总和。
# 测试：
# 先手动创建文件：
# python
# with open("nums.txt", "w") as f:
#     f.write("10\n20\nabc\n30\n")
# 调用：
# python
# print(sum_numbers_from_file("nums.txt"))       # 期望 60 (10+20+30)
# print(sum_numbers_from_file("no_such.txt"))    # 期望 "文件不存在"
# 知识清单
# 题	用到
# 一	with、"a"、if 判空、return
# 二	with、try/except (两种错误类型)、for、int()、累加
# 这一块是在函数外面，用来准备测试数据的，跑一次就行
# with open("nums.txt", "w") as f:
#     f.write("10\n20\nabc\n30\n")

# # 下面是函数定义，只负责“读取并计算”
# def sum_numbers_from_file(filename):    # 名字从 from 不是 form
#     total = 0
#     try:
#         with open(filename, "r") as f:  # 用参数 filename，不能加引号！模式是 "r"
#             for i in f:                 # for 循环一定要缩进在 with 里面
#                 try:
#                     num = int(i)
#                     total += num
#                 except ValueError:
#                     continue
#     except FileNotFoundError:
#         return "文件不存在"
#     return total

# # 测试调用
# print(sum_numbers_from_file("nums.txt"))       
# print(sum_numbers_from_file("no_such.txt"))    
# 先敲第五步（那个带菜单的完整程序），跑一次：
# 选 1，输入“你好”
# 选 2，看是否读出来
# 选 3，退出
# 重新运行程序，直接选 2，看“你好”还在不在
# while True:
#     print("1写入文件")
#     print("2.读取文件")
#     print("3.退出")
#     score=input("请输入你的选择:")
#     if score=="1":
#         y=input("请输入你要写入的内容：")
#         with open("name.txt","w")as f:
#             f.write(y)
#     elif score=="2":
#         try:
#             with open("name.txt","r")as f:
#                 x=f.read()
#                 print(f"读取成功:{x}")
#         except FileNotFoundError:
#             print("暂无此内容")
#     elif score=="3":
#         break
#     else:
#         print("输入无效，请输入1-3")