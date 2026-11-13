# 题 1：查询 + 条件 + 排序
# 写函数 get_students_by_age(age)：
# 参数是年龄；
# 查年龄等于 age 的学生；
# 按年龄降序排列；
# 用 ? 占位符；
# 用 with 写法；
# 返回 rows。
# 函数外调用 get_students_by_age(18)，for 循环打印。
# import sqlite3
# def get_students_by_age(age):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students where age=? order by age desc",(age,))
#         rows=cursor.fetchall()
#         return rows
# for i in get_students_by_age(18):
#     print(i)
# 题 2：计数 + 模糊
# 写函数 count_students_like(keyword)：
# 参数是关键字；
# 查名字里包含 keyword 的学生有多少个；
# 用 like 和 ? 占位符；
# 用 with 写法；
# 返回 rows。
# 函数外调用 count_students_like("张")，for 循环打印。
# 提示：count(*)、where name like ?、传 ('%'+keyword+'%',)。
# import sqlite3
# def count_stuednts_like(keyword):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select count(*) from students where name like ?",('%'+keyword+'%',))
#         rows=cursor.fetchall()
#         return rows
# for i in count_stuednts_like("张"):
#     print(i)
# 题 3：插入 + 验证
# 写两个函数：
# add_student(name, age)：插入学生，commit()；
# get_students_by_age(age)：查年龄等于 age 的学生，返回 rows。
# 函数外：
# text
# add_student("复习甲", 40)
# for i in get_students_by_age(40):
#     print(i)
# 预期查出 ('复习甲', 40)。
# 注意：
# insert 里不写 where；
# 列顺序 (name, age)，传参也 (name, age)；
# commit() 在 execute 后、with 里。
# import sqlite3
# def add_student(name,age):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("insert into students (name,age) values (?,?)",(name,age))
#         conn.commit()
# def get_students_by_age(age):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students where age=?",(age,))
#         rows=cursor
#         return rows
# add_student("复习甲",40)
# for i in get_students_by_age(40):
#     print(i)
# 题 1：order by + limit
# 写函数 get_top_by_age(limit_num)：
# 查 students 表所有学生；
# 按年龄降序；
# 只取前 limit_num 条；
# 用 ? 占位符；
# 用 with 写法；
# 返回 rows。
# 函数外调用 get_top_by_age(3)，for 循环打印。
# 盯住： order by age desc limit ?，order by 后面必须有列名 age，limit 在最后。
# import sqlite3
# def get_top_by_age(limit_num):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students order by age desc limit ?",(limit_num,))
#         rows=cursor.fetchall()
#         return rows
# for i in get_top_by_age(3):
#     print(i)
# 题 2：like + count(*)
# 写函数 count_students_like(keyword)：
# 查名字里包含 keyword 的学生有多少个；
# 用 like；
# 用 ? 占位符；
# 用 with 写法；
# 返回 rows。
# 函数外调用 count_students_like("张")，for 循环打印。
# 盯住： where name like ?，不是 like name=?；传参 ('%' + keyword + '%',)，逗号在。
# import sqlite3
# def count_students_like(keyword):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select count(*) from students where name like ?",('%'+keyword+'%',))
#         rows=cursor.fetchall()
#         return rows
# for i in count_students_like("张"):
#     print(i)
# 题 3：insert + commit + 验证
# 写两个函数：
# add_student(name, age)：插入学生，commit()；
# get_students_by_age(age)：查年龄等于 age 的学生，返回 rows。
# 函数外：
# text
# add_student("练习乙", 45)
# for i in get_students_by_age(45):
#     print(i)
# import sqlite3
# def add_student(name,age):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("insert into students (name,age) values (?,?)",(name,age))
#         conn.commit()
# def get_students_by_age(age):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students where age=?",(age,))
#         rows=cursor.fetchall()
#         return rows
# add_student("练习乙",45)
# for i in get_students_by_age(45):
#     print(i)
# 题 1：改错题
# 下面这段代码想查“年龄大于 18 的学生，按年龄降序”，但有三处错。你把它改对，运行，贴输出。
# text
# import sqlite3
# def get_older(age):
#     with(sqlite3.connect("students.db")) as conn:
#         cursor = conn.cursor()
#         cursor.execute("select * from students where age > ? order by age desc", (age,))
#         rows = cursor.fetchall()
#         return rows
# for i in get_older(18):
#     print(i)
# 提示： 三处错分别在“筛条件关键字”“order by 后面”“while 这个词”。改完运行，贴输出。
# 题 2：补全题
# 下面函数想查“名字里包含 keyword 的学生，按年龄升序，只取前 2 条”，但 execute 那行空着。你补全它，运行，贴输出。
# text
# import sqlite3
# def search_students(keyword):
#     with sqlite3.connect("students.db") as conn:
#         cursor = conn.cursor()
#         cursor.execute("select * from students where name like ? order by age limit 2",('%'+keyword+'%',))
#         rows = cursor.fetchall()
#         return rows
# for i in search_students("张"):
#     print(i)
# 要求： 两个空分别填 SQL 字符串和传参元组。SQL 里用两个 ?，一个给 like，一个给 limit。
# 题 3：自己设计
# 不给你代码，只给需求：
# 写函数 count_by_name_prefix(prefix)，查名字以 prefix 开头的学生有多少个，用 count(*) 和 like，用 with 写法，返回 rows。函数外调用 count_by_name_prefix("张")，for 循环打印。
# # 提示： “以……开头”是 like '张%' 这种，% 放后面。用 ? 占位，传参拼 prefix + '%'。
# import sqlite3
# def count_by_name_prefix(prefix):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select count(*) from students where name like ?",(prefix+'%',))
#         rows=cursor.fetchall()
#         return rows
# for i in count_by_name_prefix("张"):
#     print(i)
# # 题 1
# # 函数 get_by_suffix(suffix)：
# # 名字以 suffix 结尾；
# # 按年龄升序；
# # 只取前 3 条；
# # like + ?，with 写法；
# # 返回 rows。
# # 调用 get_by_suffix("三")，for 打印。
# # import sqlite3
# # def get_by_suffix(suffix):
# #     with(sqlite3.connect("students.db"))as conn:
# #         cursor=conn.cursor()
# #         cursor.execute("select * from students where name like ? order by age limit 3",('%'+suffix,))
# #         rows=cursor.fetchall()
# #         return rows
# # for i in get_by_suffix("三"):
# #     print(i)
# # 题 2
# # 函数 get_between(min_age, max_age)：
# # 年龄在 min_age 和 max_age 之间，含边界；
# # 按年龄降序；
# # and 连接两个条件，两个 ?；
# # with 写法；
# # 返回 rows。
# # 调用 get_between(18, 30)，for 打印。
# # import sqlite3
# # def get_batween(min_age,max_age):
# #     with(sqlite3.connect("students.db"))as conn:
# #         cursor=conn.cursor()
# #         cursor.execute("select * from students where age>=? and age<=? order by age desc",(min_age,max_age))
# #         rows=cursor.fetchall()
# #         return rows
# # for i in get_batween(18,20):
# #     print(i)
# # 题 3
# # 两个函数：
# # add_student(name, age)：插入 + commit()；
# # count_by_name(name)：查名字等于 name 的数量，count(*) + ?，with 写法，返回 rows。
# # 调用：
# # text
# # add_student("检查乙", 55)
# # for i in count_by_name("检查乙"):
# #     print(i)
# import sqlite3
# def add_student(name,age):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("insert into students (name,age) values (?,?)",(name,age))
#         conn.commit()
# def count_by_name(name):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select count(*) from students where name=?",(name,))
#         rows=cursor.fetchall()
#         return rows
# add_student("检查乙",55)
# for i in count_by_name("检查乙"):
#     print(i)
# 题 1：查名字包含某字、按年龄降序、只取前 2 条
# 写函数 search_students(keyword)：
# 查名字里包含 keyword 的学生；
# 按年龄降序；
# 只取前 2 条；
# 用 like 和 ? 占位符；
# 用 with 写法；
# 返回 rows。
# 函数外调用 search_students("张")，for 循环打印。
# 提示：“包含”是 '%' + keyword + '%'，前后都有 %；order by age desc limit 2。
import sqlite3
def search_students(keyword):
    with(sqlite3.connect("students.db"))as conn:
        cursor=conn.cursor()
        cursor.execute("select * from students where name like ? order by age desc limit 2",(keyword+'%',))
        rows=cursor.fetchall()
        return rows
for i in search_students("张"):
    print(i)
# 题 2：查年龄大于等于某值、按年龄升序
# 写函数 get_older(age)：
# 查年龄大于等于 age 的学生；
# 按年龄升序；
# 用 ? 占位符；
# 用 with 写法；
# 返回 rows。
# 函数外调用 get_older(20)，for 循环打印。
# 提示：大于等于是 >=，SQL 是 where age >= ?，传 (age,)。
def get_older(age):
    with(sqlite3.connect("students.db"))as conn:
        cursor=conn.cursor()
        cursor.execute("select * from students where age>=? order by age",(age,))
        rows=cursor.fetchall()
        return rows
for i in get_older(20):
    print(i)