# 实战任务：简易记账本 account.py
# 第一步：写函数 add_record(content)
# 接收用户输入的一句账单内容（比如“买饭花20”）。
# 用上面的写入公式，把它追加写进 账本.txt 里，记得在内容后面加个换行符 \n。
# 第二步：写函数 show_records()
# 用上面的读取公式，把 账本.txt 的内容读出来。
# 打印出来，看看你记的账。
# 第三步：组合运行
# 调用 add_record("今天买饭花20块")
# 调用 add_record("买水花3块")
# 调用 show_records() 打印结果。
# 去新建文件 account.py 写出来，跑通，贴代码和输出！ 这个做完，你 W09 就复习完了，下午我们就去碰你一直犯怵的 W10 类与对象！
def add_record(content):
    with open("account.txt","a",encoding="utf-8")as f:
        f.write(content+"\n")
def show_records():
    with open("account.txt","r",encoding="utf-8")as f:
        content=f.read()
        print(content)
add_record("今天买饭花20块")
add_record("买水花3块")
show_records()