# W09 检测题：带异常处理的极简记事本
# 用到：with open、"a"、"r"、try/except、while、if/elif/else
# 要求：
# 写一个命令行记事本程序，文件名为 notes.txt。
# 菜单循环：显示 1（写入）、2（读取）、3（退出），让用户选择。
# 写入功能：让用户输入内容，将其追加到 notes.txt 中，并自动换行（\n）。每次输入的内容不能为空，空内容提示“内容不能为空”。
# 读取功能：读取 notes.txt 的全部内容并打印。
# 如果文件不存在，捕获 FileNotFoundError，提示“暂无记录（文件不存在）”。
# 如果文件存在但里面是空的，提示“文件是空的”。
# 退出功能：退出程序。
# 测试流程（你必须自己跑）：
# 选 1，输入“第一行笔记”
# 选 1，输入“第二行笔记”
# 选 2，看是不是两行都在
# 退出程序，重新运行，选 2，看历史记录还在不在
# 关闭程序，把 notes.txt 删掉，重新运行选 2，看是否提示“暂无记录
while True:
    print("1.写入文件:")
    print("2.读取文件:")
    print("3.退出")
    score=input("请输入你的选择：")
    if score=="1":
        name=input("请输入内容:")
        if name=="":
            print("内容不能为空")
        else:
            with open("notes.txt","a")as f:
                f.write(name+"\n")
            print(f"写入成功{name}")
    elif score=="2":
        try:
            with open("notes.txt","r")as f:
                x=f.read()
            if x=="":
                print("文件是空的")
            else:
                print(x)
        except FileNotFoundError:
            print("暂无记录")
    elif score=="3":
        break
    else:
        print("输入无效，请输入1-3")