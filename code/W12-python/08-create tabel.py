# # 题 1：从零建库建表 + 插入 + 查询
# # 要求：
# # 新建数据库 exam.db；
# # 建表 students，两列：name text、age integer；
# # 插入三条数据：张三 18、李四 20、王五 22；
# # 查询年龄大于等于 20 的学生，按年龄降序，打印。
# # 盯住：
# # create table if not exists students (name text, age integer)，括号一开一闭；
# # insert into students (name, age) values (?, ?)，into 别拼错；
# # 插入后 conn.commit()；
# # 查询 where age >= ? order by age desc。
# # 题 2：改 + 删 + 验证
# # 在题 1 的 exam.db 上做：
# # 写函数 update_age(name, new_age)：把名字等于 name 的年龄改成 new_age，commit()；
# # 写函数 delete_student(name)：删名字等于 name 的学生，commit()；
# # 写函数 get_students_by_name(name)：查名字等于 name 的学生，返回 rows。
# # 函数外：
# # text
# # update_age("张三", 19)
# # for i in get_students_by_name("张三"):
# #     print(i)
# # delete_student("王五")
# # 结果 = get_students_by_name("王五")
# # if not 结果:
# #     print("王五已删除")
# # else:
# #     for i in 结果:
# #         print(i)
# # 盯住：
# # update students set age=? where name=?，传 (new_age, name)；
# # delete from students where name=?，from 和 where 都不能漏；
# # 两个写操作都 commit()，都不能 for；
# import sqlite3
# # with(sqlite3.connect("exam.db"))as conn:
# #     cursor=conn.cursor()
# #     cursor.execute("create table if not exists students (name text,age integer)")
# #     conn.commit()
# #     cursor.close()
# # def add_exam(name,age):
# #     with(sqlite3.connect("exam.db"))as conn:
# #         cursor=conn.cursor()
# #         cursor.execute("insert into students (name,age) values (?,?)",(name,age))
# #         conn.commit()
# # def update_age(name,new_age):
# #     with(sqlite3.connect("exam.db"))as conn:
# #         cursor=conn.cursor()
# #         cursor.execute("update students set age=? where name=?",(new_age,name))
# #         conn.commit()
# # def delete_student(name):
# #     with(sqlite3.connect("exam.db"))as conn:
# #         cursor=conn.cursor()
# #         cursor.execute("delete from students where name=?",(name,))
# #         conn.commit()
# # def get_students_by_name(name):
# #     with(sqlite3.connect("exam.db"))as conn:
# #         cursor=conn.cursor()
# #         cursor.execute("select * from students where name=?",(name,))
# #         rows=cursor.fetchall()
# #         return rows
    
# # def by_exam(age):
# #     with(sqlite3.connect("exam.db"))as conn:
# #         cursor=conn.cursor()
# #         cursor.execute("select * from students where age>=? order by age desc",(age,))
# #         rows=cursor.fetchall()
# #         return rows
# # update_age("张三", 19)
# # for i in get_students_by_name("张三"):
# #     print(i)
# # delete_student("王五")
# # x = get_students_by_name("王五")
# # if not x:
# #     print("王五已删除")
# # else:
# #     for i in x:
# #         print(i)
        
# # 查询空结果用 if not 结果: 判断。
# # 题 3：统计 + 模糊 + 限制
# # 在 exam.db 上做：
# # 写函数 count_by_age(age)：数年龄等于 age 的学生有多少个，count(*)，返回 rows
# # 写函数 search_like(keyword, n)：查名字里包含 keyword 的学生，按年龄升序，只取前 n 条，返回 rows。
# # 函数外：
# # text
# # for i in count_by_age(19):
# #     print(i)
# # for i in search_like("张", 2):
# #     print(i)
# # 盯住：
# # count(*) 用 where age=?，传 (age,)；
# # like 用 where name like ?，传 ('%'+keyword+'%', n)；
# # 两个 ? 时元组两个值，顺序对应；
# # order by age limit ?，limit 在最后。
# def count_by_age(age):
#     with(sqlite3.connect("exam.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select count(*) from students where age=?",(age,))
#         rows=cursor.fetchall()
#         return rows
# def search_like(keyword,n):
#     with(sqlite3.connect("exam.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students where name like ? order by age limit ?",('%'+keyword+'%',n))
#         rows=cursor.fetchall()
#         return rows
# for i in count_by_age(19):
#     print(i)
# for i in search_like("张", 2):
#     print(i)
# 题 1：从零建库建表 + 增删改查全流程
# 新建数据库 final.db，建表 students（name text、age integer），然后写四个函数：
# add_student(name, age)：插入学生，commit()；
# get_students_by_age(age)：查年龄等于 age 的学生，按名字升序，返回 rows；
# update_age(name, new_age)：把名字等于 name 的年龄改成 new_age，commit()；
# delete_student(name)：删名字等于 name 的学生，commit()。
# 函数外按顺序调用：
# text
# add_student("张三", 18)
# add_student("李四", 20)
# add_student("王五", 22)
# add_student("赵六", 20)
# for i in get_students_by_age(20):
#     print(i)
# update_age("张三", 19)
# for i in ge_students_by_age(19):
#     print(i)
# delete_student("王五")
# 结果 = get_students_by_age(22)
# if not 结果:
#     print("王五已删除")
# else:
#     for i in 结果:
#         print(i)
# 盯住：
# create table if not exists students (name text, age integer)，括号一开一闭；
# insert into 别拼成 insert info；
# update students set age=? where name=?；
# delete from students where name=?；
# 三个写操作都 commit()，都不能 for；
# 查询 SQL 的 from 别拼成 form。
# import sqlite3
# with(sqlite3.connect("final.db"))as conn:
#     cursor=conn.cursor()
#     cursor.execute("create table if not exists students(name text,age integer)")
#     conn.commit()
#     cursor.close()
# def add_student(name,age):
#     with(sqlite3.connect("final.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("insert into students (name,age) values (?,?)",(name,age))
#         conn.commit()
# def get_students_by_age(age):
#     with(sqlite3.connect("final.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students where age=? order by age",(age,))
#         rows=cursor.fetchall()
#         return rows
# def update_age(name,new_age):
#     with(sqlite3.connect("final.db"))as conn:
#             cursor=conn.cursor()
#             cursor.execute("update students set age=? where name=?",(new_age,name))
#             conn.commit()
# def delete_student(name):
#      with(sqlite3.connect("final.db"))as conn:
#              cursor=conn.cursor()
#              cursor.execute("delete from students where name=?",(name,))
#              conn.commit()
# add_student("张三", 18)
# add_student("李四", 20)
# add_student("王五", 22)
# add_student("赵六", 20)
# for i in get_students_by_age(20):
#     print(i)
# update_age("张三", 19)
# for i in get_students_by_age(19):
#     print(i)
# delete_student("王五")
# x = get_students_by_age(22)
# if not x:
#     print("王五已删除")
# else:
#     for i in x:
#         print(i)
# 题 2：统计 + 模糊 + 限制 + 条件
# 在题 1 的 final.db 上，写三个函数：
# count_by_age(age)：数年龄等于 age 的学生有多少个，count(*)，返回 rows；
# search_like(keyword, n)：查名字里包含 keyword 的学生，按年龄降序，只取前 n 条，返回 rows；
# get_between(min_age, max_age)：查年龄在 min_age 和 max_age 之间（含边界）的学生，按年龄升序，返回 rows。
# 函数外：
# text
# for i in count_by_age(20):
#     print(i)
# for i in search_like("张", 2):
#     print(i)
# for i in get_between(18, 22):
#     print(i)
# 盯住：
# count(*) 用 where age=?，传 (age,)；
# like 用 where name like ?，传 ('%'+keyword+'%', n)，两个 ? 顺序对应；
# between 用 where age >= ? and age <= ?，传 (min_age, max_age)；
# order by age desc limit ?，limit 在最后；
# 单元素元组 (age,) 逗号不能丢。
# import sqlite3
# def count_by_age(age):
#     with(sqlite3.connect("final.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select count(*) from students where age=?",(age,))
#         rows=cursor.fetchall()
#         return rows
# def search_like(keyword,n):
#     with(sqlite3.connect("final.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students where name like ? order by age desc limit ?",('%'+keyword+'%',n))
#         rows=cursor.fetchall()
#         return rows
# def get_between(min_age,max_age):
#     with(sqlite3.connect("final.db"))as conn:
#             cursor=conn.cursor()
#             cursor.execute("select * from students where age>=? and age<=? order by age",(min_age,max_age))
#             rows=cursor.fetchall()
#             return rows
# for i in count_by_age(20):
#     print(i)
# for i in search_like("张", 2):
#     print(i)
# for i in get_between(18, 22):
#     print(i)
# import sqlite3
# def by_final():
#     with(sqlite3.connect("final.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students order by age desc")
#         rows=cursor.fetchall()
#         return rows
# for i in by_final():
#     print(i)
# 题 1：查询 + 条件 + 排序 + 限制
# 在 final.db 上，写函数 get_top_by_age(limit_num)：
# 查 students 表所有学生，按年龄降序；
# 只取前 limit_num 条；
# 用 ? 占位符；
# 用 with 写法；
# 返回 rows。
# 函数外调用 get_top_by_age(2)，for 循环打印。
# 盯住： order by age desc limit ?，limit 在最后；传 (limit_num,)。
# import sqlite3
# def get_top_by_age(limit_num):
#     with(sqlite3.connect("final.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students order by age desc limit ?",(limit_num,))
#         rows=cursor.fetchall()
#         return rows
# for i in get_top_by_age(2):
#     print(i)
# 题 2：模糊 + 排序 + 函数
# 在 final.db 上，写函数 search_students(keyword)：
# 查名字里包含 keyword 的学生；
# 按年龄升序；
# 用 like 和 ? 占位符；
# 用 with 写法；
# 返回 rows。
# 函数外调用 search_students("张")，for 循环打印。
# 盯住： “包含”是 '%' + keyword + '%'，前后都有 %；order by age。
# import sqlite3
# def search_students(keyword):
#     with(sqlite3.connect("final.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students where name like ?",('%'+keyword+'%',))
#         rows=cursor.fetchall()
#         return rows
# for i in search_students("张"):
#     print(i)
# 题 3：插入 + 删除 + 验证
# 在 final.db 上，写三个函数：
# add_student(name, age)：插入学生，commit()；
# delete_student(name)：删名字等于 name 的学生，commit()；
# get_students_by_name(name)：查名字等于 name 的学生，返回 rows。
# 函数外：
# text
# add_student("临时丁", 30)
# for i in get_students_by_name("临时丁"):
#     print(i)
# delete_student("临时丁")
# 结果 = get_students_by_name("临时丁")
# if not 结果:
#     print("临时丁已删除")
# else:
#     for i in 结果:
#         print(i)
# 盯住： insert into 别拼错；delete from 别漏 where；两个写操作都 commit()，都不能 for；单元素元组 (name,) 逗号别丢。
import sqlite3
def add_students(name,age):
    with(sqlite3.connect("final.db"))as conn:
        cursor=conn.cursor()
        cursor.execute("insert into students (name,age) values (?,?)",(name,age))
        conn.commit()
def delete_studen(name):
    with(sqlite3.connect("final.db"))as conn:
        cursor=conn.cursor()
        cursor.execute("delete from students where name=?",(name,))
        conn.commit()
def get_students_by_name(name):
    with(sqlite3.connect("final.db"))as conn:
            cursor=conn.cursor()
            cursor.execute("select * from students where name=?",(name,))
            rows=cursor.fetchall()
            return rows
add_students("临时丁",30)
for i in get_students_by_name("临时丁"):
     print(i)
delete_studen("临时丁")
g=get_students_by_name("临时丁")
if not g:
     print("已删除")
else:
     for i in g:
          print(i)