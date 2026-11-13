# # 先按题写 update_age(name, new_age)，SQL 是：
# # text
# # update students set age = ? where name = ?
# # 两个 ?，传 (new_age, name)，commit()。写完运行，贴输出。
# import sqlite3
# def update_age(name,new_age):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("update students set age=? where name=?",(new_age,name))
#         conn.commit()
# def select_age(name,new_age):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students where age=? and name=? order by age desc",(new_age,name))
#         rows=cursor.fetchall()
#         return rows
# update_age("张三",19)
# for i in select_age("张三",19):
#     print(i)
# 题 1：改年龄 + 按名字查验证
# 写两个函数：
# update_age(name, new_age)：把名字等于 name 的学生的年龄改成 new_age，commit()；
# get_students_by_name(name)：查名字等于 name 的学生，按年龄降序，return rows。
# 函数外：
# text
# update_age("李四", 21)
# for i in get_students_by_name("李四"):
#     print(i)
# 盯住：
# update 函数直接调用，不要 for；
# 查询函数 for 时要加括号和参数：get_students_by_name("李四")；
# 查询 SQL：select * from students where name=? order by age desc，where 不能漏。
# import sqlite3
# def update_age(name,new_age):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("update students set age=? where name=?",(new_age,name))
#         conn.commit()
# def update(name):
#      with(sqlite3.connect("students.db"))as conn:
#             cursor=conn.cursor()
#             cursor.execute("select * from students where name=? order by age desc",(name,))
#             rows=cursor.fetchall()
#             return rows
# update_age("李四",25)
# for i in update("李四"):
#      print(i)
# 题 2：改年龄 + 按年龄查验证
# 写两个函数：
# update_age(name, new_age)：把名字等于 name 的学生的年龄改成 new_age，commit()；
# get_students_by_age(age)：查年龄等于 age 的学生，按名字升序，return rows。
# 函数外：
# text
# update_age("王五", 22)
# for i in get_students_by_age(22):
#     print(i)
# 盯住：
# 两个函数名字不能重复，一个 update_age，一个 get_students_by_age；
# get_students_by_age(22) 调用时括号和参数不能少；
# 查询 SQL：select * from students where age=? order by name。
import sqlite3
def update_age(name,new_age):
    with(sqlite3.connect("students.db"))as conn:
        cursor=conn.cursor()
        cursor.execute("update students set age=? where name=?",(new_age,name))
        conn.commit()
def get_students(age):
    with(sqlite3.connect("students.db"))as conn:
        cursor=conn.cursor()
        cursor.execute("select * from students where age=? order by age",(age,))
        rows=cursor.fetchall()
        return rows
update_age("测试甲",99)
for i in get_students(99):
    print(i)