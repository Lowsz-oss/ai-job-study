# 题 1：删一个学生 + 验证
# 写两个函数：
# delete_student(name)：删名字等于 name 的学生，commit()；
# get_students_by_name(name)：查名字等于 name 的学生，返回 rows。
# 函数外：
# text
# delete_student("测试乙")
# for i in get_students_by_name("测试乙"):
#     print(i
# 预期：删完再查，输出为空。
# # 盯住： delete from students where name=?，from 不能漏，where 不能漏，commit() 不能漏。
import sqlite3
def delete_student(name):
    with(sqlite3.connect("students.db"))as conn:
        cursor=conn.cursor()
        cursor.execute("delete from students where name=?",(name,))
        conn.commit()
def students_total(name):
     with(sqlite3.connect("students.db"))as conn:
            cursor=conn.cursor()
            cursor.execute("select * from students where name=? order by age desc",(name,))
            rows=cursor.fetchall()
            return rows
delete_student("测试乙")
x=students_total("测试乙")
if not x:
     print("没有该学生姓名")
else:
     for i in x:
          print(i)
# 题 2：删某年龄的学生 + 验证
# 写两个函数：
# delete_by_age(age)：删年龄等于 age 的学生，commit()；
# count_by_age(age)：查年龄等于 age 的学生有多少个，用 count(*)，返回 rows。
# 函数外：
# text
# delete_by_age(99)
# for i in count_by_age(99):
#     print(i)
# 预期：删完再数，输出 (0,)。
# 盯住： delete from students where age=?，传 (age,)，逗号别丢；count(*) 用 where age=?。
import sqlite3
def delete_student(name):
    with(sqlite3.connect("students.db"))as conn:
        cursor=conn.cursor()
        cursor.execute("delete from students where name=?",(name,))
        conn.commit()
def students_total(name):
     with(sqlite3.connect("students.db"))as conn:
            cursor=conn.cursor()
            cursor.execute("select count(*) from students where name=?",(name,))
            rows=cursor.fetchall()
            return rows
delete_student(99)
y=students_total(99)
if not y:
     print("没有找到此数据")
else:
     for i in y:
          print(i)
# 题 3：先插入，再删除，再验证
# 写三个函数：
# add_student(name, age)：插入学生，commit()；
# delete_student(name)：删名字等于 name 的学生，commit()；
# get_students_by_name(name)：查名字等于 name 的学生，返回 rows。
# 函数外：
# text
# add_student("临时丙", 60)
# for i in get_students_by_name("临时丙"):
#     print(i)
# delete_student("临时丙")
# for i in get_students_by_name("临时丙"):
#     print(i)
# 预期：第一次查有 ('临时丙', 60)，删完第二次查为空。
# 盯住： insert 用 insert into，delete 用 delete from，别混；两个写操作都要 commit()；两个写操作都不能 for。
# 三题分开写、分开跑。先写题 1，跑通贴输出；再写题 2；再写题 3。报错带三样：完整 Traceback、最小复现代码、已试过什么。
import sqlite3
def delete_student(name,age):
    with(sqlite3.connect("students.db"))as conn:
        cursor=conn.cursor()
        cursor.execute("insert into students (name,age) values (?,?)",(name,age))
        conn.commit()
import sqlite3
def delete_students(name):
    with(sqlite3.connect("students.db"))as conn:
        cursor=conn.cursor()
        cursor.execute("delete from students where name=?",(name,))
        conn.commit()
def students_total(name):
     with(sqlite3.connect("students.db"))as conn:
            cursor=conn.cursor()
            cursor.execute("select * from students where name=?",(name,))
            rows=cursor.fetchall()
            return rows
delete_student("临时丙",60)
delete_students("临时丙")
x=students_total("临时丙")
if not x:
     print("已删除")
else:
     for i in x:
          print(i)