# 检测题（字符串方法 + 拼接）
# 用到：strip()、upper()、split()、f-string

# 题目：

# python
# text = "  hello world python  "
# 要求：

# 去掉两端空白，存进变量 clean

# 转大写，打印

# 按空格拆分，打印列表

# 用 f-string 打印：处理后的文本是：HELLO WORLD PYTHON（注意全是占位符）

# 期望输出：

# text
# HELLO WORLD PYTHON
# ['hello', 'world', 'python']
# 处理后的文本是：HELLO WORLD PYTHON
# text=" hello world python "
# clern=text.strip()
# print(clern.upper())

# print(clern.split())
# print(f"处理后的文本是:{clern.upper()}")
# 第一题：提取文件名
# 用到：split()、[-1]
# 题目：
# python
# path = "C:/Users/wang4/Desktop/求职学习/code/test.py"
# # 要求：提取出文件名 test.py，并打印。
# # 期望输出：
# # text
# # test.py
# # 提示：
# # 路径用 / 分隔，可以用 split("/") 拆开
# # 拆开后的列表，最后一个元素就是文件名
# print(path.split("/")[-1])
# # 第二题：判断后缀
# # 用到：endswith()、if/else
# # 题目：
# # python
# files = ["test.py", "image.jpg", "data.txt", "app.exe", "readme.md"]
# # 要求：
# # 遍历 files，如果是以 .py 结尾的，打印 xxx 是 Python 文件；否则打印 xxx 不是 Python 文件。
# # 期望输出：
# # text
# # test.py 是 Python 文件
# # image.jpg 不是 Python 文件
# # data.txt 不是 Python 文件
# # app.exe 不是 Python 文件
# # readme.md 不是 Python 文件
# # 提示：
# # 用 for f in files: 遍历
# # 用 if f.endswith(".py"): 判断
# for i in files:
#     if i.endswith(".py"):
#         print(f"{i}是Python文件")
#     else:
#         print(f"{i}不是Python文件")
# 第一题：文本清洗与统计
# 用到：strip()、split()、字典统计、f-string
# 题目：
# 写一个函数 clean_and_count(text)。
# 要求：
# 用 strip() 去掉首尾空白
# 用 split() 拆成词列表
# 用字典统计每个词出现次数
# 用 f-string 打印每个词和次数：词 -> 次数
# 返回这个字典
# 测试：
# python
# text = "  python is fun python is great  "
# # result = clean_and_count(text)
# # 期望输出（顺序可能不同）：
# # text
# # python -> 2
# # is -> 2
# # fun -> 1
# # great -> 1
# # {'python': 2, 'is': 2, 'fun': 1, 'great': 1}
# # (最后一行的字典打印可以加，用来验证返回值)
# def clean_and_count(text):
#     x=text.strip()
#     y=x.split()
#     lists={}
#     for i in y:
#         if i in lists:
#             lists[i]+=1
#         else:
#             lists[i]=1
#     for i in lists:
#         print(f"{i}:{lists[i]}")
#     return lists
# text = "  python is fun python is great  "
# result=clean_and_count(text)
# print(result)
# # 第二题：手机号脱敏
# # 用到：字符串切片、len()、f-string
# # 题目：
# # 写一个函数 mask_phone(phone)。
# # 要求：
# # 接收一个 11 位手机号字符串（如 "13812345678"）
# # 保留前 3 位和后 4 位，中间 4 位替换为 ****
# # 返回处理后的字符串
# # 测试：
# # python
# # print(mask_phone("13812345678"))  # 138****5678
# # print(mask_phone("13900001111"))  # 139****1111
# # 提示：
# # 切片：phone[:3] 取前三位，phone[-4:] 取后四位
# # 拼接：phone[:3] + "****" + phone[-4:]
# def mask_phone(phone):
#     return phone[:3]+"****"+phone[-4:]
# print(mask_phone("13812345678"))
# print(mask_phone("13900001111"))
# 第一题：文本格式化
# 用到：strip()、title()、f-string
# 题目：
# 写一个函数 format_name(name)。
# 要求：
# 去掉首尾空白：strip()
# 把每个单词首字母大写，其余小写：title()
# 返回格式化后的字符串
# 测试：
# python
# print(format_name("  john DOE  "))  # John Doe
# print(format_name(" alice smith ")) # Alice Smith
# def format_name(name):
#     x=name.strip()
#     y=x.title()
#     return y
# print(format_name("  john DOE  "))
# print(format_name(" alice smith "))
# # 第二题：文本清洗与切分
# # 用到：strip()、replace()、split()
# # 题目：
# # 写一个函数 clean_and_split(text)。
# # 要求：
# # 去掉首尾空白：strip()
# # 把所有的逗号 , 替换成空格：replace(",", " ")
# # 按空格拆分：split()
# # 返回拆分后的列表
# # 测试：
# # python
# # print(clean_and_split("  apple,banana, orange  "))  # ['apple', 'banana', 'orange']
# # print(clean_and_split("a,b,c"))  
# def clean_and_split(text):
#     x=text.strip()
#     y=x.replace(","," ")
#     s=y.split()
#     return s
# print(clean_and_split("  apple,banana, orange  "))
# print(clean_and_split("a,b,c"))  
# 第一题：提取邮箱用户名
# 用到：split()、切片、f-string
# 题目：
# 写一个函数 get_username(email)。
# 要求：
# "zhangsan@example.com"
# 用 split("@") 按 @ 拆分
# 提取 @ 前面的部分（用户名）
# 返回用户名
# 测试：
# python
# print(get_username("zhangsan@example.com"))  # zhangsan
# print(get_username("lisi@qq.com"))           # lisi
# 提示：
# email.split("@") 得到 ['zhangsan', 'example.com']
# 取第一个元素 [0]
# def get_username(email):
#     y=email.split("@")
#     user=y[0]
#     return user
# print(get_username("zhangsan@example.com"))  # zhangsan
# print(get_username("lisi@qq.com")) 
# # 第二题：密码强度检测
# # 用到：len()、if/elif/else、return
# # 题目：
# # 写一个函数 check_password(pwd)。
# # 要求：
# # 长度小于 6 → 返回 "弱"
# # 长度 6 到 10（含 6 和 10）→ 返回 "中"
# # 长度大于 10 → 返回 "强"
# # 测试：
# # python
# # print(check_password("123"))          # 弱
# # print(check_password("123456"))       # 中
# # print(check_password("12345678901"))  # 强
# def check_password(pwd):
#     if len(pwd)<6:
#         return "弱"
#     elif len(pwd)<6 and len(pwd)>10:
#         return "中"
#     else:
#         return "强"
# print(check_password("123"))          # 弱
# print(check_password("123456"))       # 中
# print(check_password("12345678901"))  # 强
# 第一题：提取文件扩展名
# 用到：split()、切片 [-1]、return
# 题目：
# 写一个函数 get_extension(filename)，提取文件的扩展名。
# 示例：
# python
# print(get_extension("test.py"))        # py
# print(get_extension("archive.tar.gz")) # gz
# print(get_extension("readme.md"))      # md
# 提示：
# 文件扩展名是最后一个 . 后面的内容。
# 先用 filename.split(".") 切成列表。
# 用 [-1] 取列表的最后一个元素。
def get_extension(filename):
    x=filename.split(".")
    return x[-1]
print(get_extension("test.py"))        # py
print(get_extension("archive.tar.gz")) # gz
print(get_extension("readme.md"))      # md
# 第二题：统计大写字母
# 用到：for、.isupper()、计数、return
# 题目：
# 写一个函数 count_upper(text)，统计字符串里有多少个大写字母。
# 示例：
# python
# print(count_upper("Hello World"))  # 2
# print(count_upper("PYTHON"))       # 6
# print(count_upper("abc123"))       # 0
# 提示：
# 字符串方法 .isupper() 判断一个字符是不是大写字母。
# 设一个计数器 count = 0。
# 用 for c in text: 遍历每个字符。
# 如果 c.isupper() 为 True，count += 1。
# 最后 return count。
def count_upper(text):
    count=0
    for i in text:
        if i.isupper()==True:
            count+=1
    return count
print(count_upper("Hello World"))  # 2
print(count_upper("PYTHON"))       # 6
print(count_upper("abc123"))       # 0