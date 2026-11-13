# 综合小项目：学生管理
# 目标：把 W12 学的建库、建表、增、删、改、查串成一个小程序，一个文件跑通。
# 规则：
# 我先讲项目结构和每一步逻辑，不直接给完整代码；
# 你按步骤自己写，一次写一块，跑通再写下一块；
# 报错必须带三样：完整 Traceback + 最小复现代码 + 已试过什么；
# 查询函数 return rows、for 打印放函数外；
# 写操作直接调用、不 for、必须 commit()；
# 一题一文件，项目用一个文件，但功能分函数写。
# 项目功能（五个函数 + 一个菜单）：
# init_db()：建库建表，表 students，列 name text、age integer；
# add_student(name, age)：插入学生，commit()；
# get_all_students()：查全部学生，按年龄升序，返回 rows；
# update_age(name, new_age)：改年龄，commit()；
# delete_student(name)：删学生，commit()；
# 一个简单循环菜单，让用户输入 1-5 选功能，0 退出。
# 分步写，别一次全写：
# 第 1 步：先写 init_db()，跑通；
# 第 2 步：写 add_student()，跑通；
# 第 3 步：写 get_all_students()，跑通；
# 第 4 步：写 update_age()、delete_student()，跑通；
# 第 5 步：最后加菜单循环。
# import sqlite3
# def init_db():
#     with(sqlite3.connect("manage.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("create table if not exists student (name text,age integer)")
#         conn.commit()
#         cursor.close()
# def add_student(name,age):
#     with(sqlite3.connect("manage.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("insert into student (name,age) values (?,?)",(name,age))
#         conn.commit()

# def get_all_students():
#      with(sqlite3.connect("manage.db"))as conn:
#             cursor=conn.cursor()
#             cursor.execute("select * from student order by age")
#             rows=cursor.fetchall()
#             return rows
# def update_age(name,new_age):
#      with(sqlite3.connect("manage.db"))as conn:
#              cursor=conn.cursor()
#              cursor.execute("update student set age=? where name=?",(new_age,name))
#              conn.commit()
#              return cursor.rowcount
# def delete_student(name):
#       with(sqlite3.connect("manage.db"))as conn:
#             cursor=conn.cursor()
#             cursor.execute("delete from student where name=?",(name,))
#             conn.commit()
#             return cursor.rowcount
# while True:
#      print("1,新建数据库和表:")
#      print("2,添加内容:")
#      print("3,查看所有:")
#      print("4,修改年龄:")
#      print("5,删除学生:")
#      print("0,退出")
#      students=input(str("请输入你的选择:"))
#      if students=="1":
#           init_db()
#           print("新建成功")
#      elif students=="2":
#           name=input("请输入名字:")
#           age=int(input("请输入年龄:"))
#           add_student(name,age)
#           print(f"添加成功:{name}{age}")
#      elif students=="3":
#           x=get_all_students()
#           if not x:
#                print("暂无此人")
#           else:
#                for i in x:
#                     print(f"查询成功{i}")
#      elif students=="4":
#           name=input("请输入你要修改的名字:")
#           new_age=int(input("请输入你要修改的年龄:"))
#           x=update_age(name,new_age)
#           if x==0:
#                print("暂无此人")
#           else:
#               print("修改成功")
#      elif students=="5":
#           name=input("请输入你要修改的姓名:")
#           x=delete_student(name)
#           if x==0:
#                print("暂无此人")
#           else:
#               print("删除成功")
#      elif students=="0":
#           print("退出成功")
#           break
#      else:
#           print("输入无效,请输入0-5")
# 项目需求
# 数据库文件：school.db
# 表名：students
# 列：name text、age integer
# 做一个命令行菜单，循环运行，支持以下功能：
# 建库建表：建 school.db 和 students 表；
# 添加学生：输入名字和年龄，插入数据库；
# 查看全部学生：按年龄升序打印所有学生；
# 按年龄查询：输入年龄，打印该年龄的所有学生；
# 修改年龄：输入名字和新年龄，修改年龄，并提示“修改成功”或“没找到该学生”；
# 删除学生：输入名字，删除学生，并提示“删除成功”或“没找到该学生”；
# 退出：打印“退出成功”并结束程序。
# 要求
# 用 ? 占位符，不用字符串拼接；
# 用 with sqlite3.connect(...) as conn:；
# 查询函数 return rows，for 打印放函数外；
# 写操作 commit()，修改和删除用 return cursor.rowcount 判断是否找到；
# 菜单用 while True，选 0 退出；
# 输入年龄用 int()；
# 写操作不能 for。
# 交付
# 写完后运行，依次测试：
# 建表；
# 添加两个学生；
# 查看全部；
# 按年龄查一个；
# 改一个存在的、一个不存在的；
# 删一个存在的、一个不存在的；
# 退出。
import sqlite3
def school_db():
    with(sqlite3.connect("school.db"))as conn:
        cursor=conn.cursor()
        cursor.execute("create table if not exists students (name text,age integer)")
        conn.commit()
def add_students(name,age):
    with(sqlite3.connect("school.db"))as conn:
        cursor=conn.cursor()
        cursor.execute("insert into students (name,age) values (?,?)",(name,age))
        conn.commit()
def total_students():
    with(sqlite3.connect("school.db"))as conn:
        cursor=conn.cursor()
        cursor.execute("select * from students order by age")
        rows=cursor.fetchall()
        return rows
def update_students(name,age):
    with(sqlite3.connect("school.db"))as conn:
            cursor=conn.cursor()
            cursor.execute("update students set age=? where name=?",(age,name))
            conn.commit()
            return cursor.rowcount
def delete_students(name):
     with(sqlite3.connect("school.db"))as conn:
             cursor=conn.cursor()
             cursor.execute("delete from students where name=?",(name,))
             conn.commit()
             return cursor.rowcount
while True:
     print(1,"新建数据库:")
     print(2,"添加学生:")
     print(3,"查看全部学生:")
     print(4,"修改年龄:")
     print(5,"删除学生:")
     print("quit","退出")
     choice=input("请输入你的选择:")
     if choice=="1":
          school_db()
          print("新建成功")
     elif choice=="2":
          name=input("请输入你的姓名:")
          age=int(input("请输入你的年龄:"))
          add_students(name,age)
          print("添加成功")
     elif choice=="3":
          x=total_students()
          if not x:
               print("暂无此人")
          else:
               for i in x:
                    print(f"查询成功{i}")
     elif choice=="4":
          name=input("请输入名字:")
          age=int(input("请输入新年龄:"))
          x=update_students(name,age)
          if x==0:
               print("没有找到该学生")
          else:
               print("修改成功")
     elif choice=="5":
          name=input("请输入姓名:")
          x=delete_students(name)
          if x==0:
               print("没有找到该学生")
          else:
               print("删除成功")
     elif choice=="quit":
          break
     else:
          print("输入无效,请输入1-5")