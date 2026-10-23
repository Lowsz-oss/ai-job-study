# 检测题一：写入并读取
# python
# # 1. 用 "w" 模式打开 note.txt，写入 "这是我的第一条笔记"，关闭
# # 2. 用 "r" 模式打开，读取并打印，关闭
# 期望输出：
# text
# 这是我的第一条笔记
# x=open("note.txt","w")
# x.write("这是我的第一条笔记")
# x.close()
# x=open("note.txt","r")
# y=x.read()
# print(y)
# x.close()
# # 检测题二：追加内容
# # python
# # # 1. 用 "a" 模式打开 note.txt，追加 "\n这是我的第二条笔记"，关闭
# # # 2. 用 "r" 模式打开，读取并打印，关闭
# # 期望输出：
# # text
# # 这是我的第一条笔记
# # 这是我的第二条笔记
# x=open("note.txt","a")
# x.write("\n这是我的第二条笔记")
# x.close()
# x=open("note.txt","r")
# y=x.read()
# print(y)
# x.close()
# 题目：通讯录文件存储
# 用到：open()、"w"/"a"/"r"、write()、read()、close()、def、参数、return
# 要求：
# 你需要把之前 W05 做的通讯录（只能存在内存里，一关程序就没了）改成能存进文件的版本。为了不搞太复杂，我们只做最核心的三个功能。
# 第一步：写三个函数
# save_contact(name)
# 接收一个联系人姓名。
# 用 "a" 模式打开 contacts.txt，把名字写进去，后面加个换行符 \n。
# 不需要返回值。
# read_contacts()
# 不需要参数。
# 用 "r" 模式打开 contacts.txt，读取全部内容。
# 返回读到的内容（字符串）。
# clear_contacts()
# 不需要参数。
# 用 "w" 模式打开 contacts.txt，写个空字符串 ""（相当于清空文件）。
# 不需要返回值。
# 第二步：在函数外面调用测试
# python
# clear_contacts()             # 先清空文件，保证测试干净
# save_contact("张三")         # 存一个
# save_contact("李四")         # 再存一个
# content = read_contacts()    # 读出来
# print(content)               # 打印
# 期望输出：
# text
# 张三
# 李四
def clear_contacts():
    with open("contacts.txt","w")as f:
        pass
def save_contact(name):
    with open("contacts.txt","a")as f:
        f.write(name+"\n")
def read_contacts():
    with open("contacts.txt","r")as f:
        w=f.read()
    return w
clear_contacts()             # 先清空文件，保证测试干净
save_contact("张三")         # 存一个
save_contact("李四")         # 再存一个
content = read_contacts()    # 读出来
print(content)               # 打印 
    
    