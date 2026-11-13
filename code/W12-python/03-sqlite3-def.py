# 写函数 get_students_by_age(age)：
# 函数里连接、游标、execute、fetchall；
# 先关游标、关连接；
# return rows，写在函数里、不在任何 for 里；
# 函数外调用 get_students_by_age(18)，用 for 打印结果。
# SQL 先用 "select * from students where age=" + str(age) 拼。写完运行，贴输出。报错按铁律带三样：完整 Traceback 原文 + 你写的最小复现代码 + 已试过什么。
# 先写，写完发我。
# import sqlite3
# def get_students_by_age(age):
#     with sqlite3.connect("students.db")as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students where age=?",(age,))
#         rows=cursor.fetchall()
#         return rows
# for i in get_students_by_age(18):
#     print(i)
# 题 1：函数 + 条件 + 排序
# 写函数 get_students_by_name(name)：
# 参数是名字；
# 查 students 表里名字等于 name 的学生；
# 用 ? 占位符；
# 按年龄降序排列；
# 用 with 写法；
# 返回 rows。
# 函数外调用 get_students_by_name("张三")，for 循环打印。
# import sqlite3
# def get_students_by_name(name):
#     with (sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students where name=? order by age desc ",(name,))
#         rows=cursor.fetchall()
#         return rows
# for i in get_students_by_name("张三"):
#     print(i)
# # 题 2：函数 + 模糊 + 限制
# # 写函数 get_top_students(keyword)：
# # 参数是关键字；
# # 查名字里包含这个关键字的学生，用 like；
# # 按年龄降序排列；
# # 只取前 2 条；
# # 用 ? 占位符；
# # 用 with 写法；
# # 返回 rows。
# # 函数外调用 get_top_students("张")，for 循环打印。
# def get_top_students(keyword):
#     with (sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students where name like ? order by age desc limit 2",('%'+keyword+'%',))
#         rows=cursor.fetchall()
#         return rows
# for i in get_top_students("张"):
#     print(i)
# # 题 3：函数 + 计数
# # 写函数 count_students_by_age(age)：
# # 参数是年龄；
# # 查这个年龄有多少学生，用 count(*)；
# # 用 ? 占位符；
# # 用 with 写法；
# # 返回 rows。
# # 函数外调用 count_students_by_age(18)，for 循环打印。
# # 提示：count(*) 返回的也是一行结果，所以还是 fetchall() 取，for 打印。
# def count_students_by_age(age):
#     with (sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select count(*) from students where age=?",(age,))
#         rows=cursor.fetchall()
#         return rows
# for i in count_students_by_age(18):
    # print(i)
# 题 1：and + 函数 + 计数
# 写函数 count_students_by_name_and_age(name, age)：
# 参数是名字和年龄；
# 查同时满足“名字等于 name 并且 年龄等于 age”的学生有多少个；
# 用 count(*)；
# 用 ? 占位符，注意有两个 ?，元组里也要有两个值，顺序对应；
# 用 with 写法；
# 返回 rows。
# 函数外调用 count_students_by_name_and_age("张三", 18)，for 循环打印。
# 提示：SQL 里两个 ?，传参元组是 (name, age)，顺序不能反。
# import sqlite3
# def count_students_by_name_and_age(name,age):
#     with (sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select count(*) from students where name=? and age=?",(name,age,))
#         rows=cursor.fetchall()
#         return rows
# for i in count_students_by_name_and_age("张三",18):
#     print(i)
# # 题 2：or + 排序 + 限制 + 函数
# # 写函数 get_students_by_two_ages(age1, age2)：
# # 参数是两个年龄；
# # 查年龄等于 age1 或者 等于 age2 的学生；
# # 按年龄升序排列；
# # 只取前 3 条；
# # 用 ? 占位符，两个 ?，元组 (age1, age2)；
# # 用 with 写法；
# # 返回 rows。
# # 函数外调用 get_students_by_two_ages(18, 20)，for 循环打印。
# # 提示：where age=? or age=?，order by age，limit 3，顺序是 where → order by → limit。
# # 两题分开写、分开跑。先写题 1，跑通贴输出，再写题 2。报错按铁律带三样。
# import sqlite3
# def get_students_by_two_ages(age1,age2):
#     with (sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students where age=? or age=? order by age limit 3",(age1,age2,))
#         rows=cursor.fetchall()
#         return rows
# for i in get_students_by_two_ages(18,20):
#     print(i)
# 现在出 2 道复习题
# 题 1：写函数 get_students_by_age(age)，查年龄等于 age 的学生，按年龄降序，用 ? 占位符和 with 写法，返回 rows。函数外 for 打印 get_students_by_age(20)。
# 题 2：写函数 count_students_by_name(keyword)，查名字里包含 keyword 的学生有多少个，用 like、? 占位符、with 写法，返回 rows。函数外 for 打印 count_students_by_name("张")。
# 规矩：return rows 在函数体、不在 for 里；for 打印放函数外；查询不写 commit()。一题一个文件，跑通贴输出。报错带三样。
# import sqlite3
# def get_students_by_age(age):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students where age=? order by age desc",(age,))
#         rows=cursor.fetchall()
#         return rows
# for i in get_students_by_age(20):
#     print(i)

# import sqlite3
# def count_students_by_name(keyword):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select count(*) from students where name like ?",('%'+keyword+'%',))
#         rows=cursor.fetchall()
#         return rows
# for i in count_students_by_name("张"):
#     print(i)
# 题 1：and + 指定列 + 函数
# 写函数 get_names_by_age_and_name(age, name)：
# 参数是年龄和名字；
# 查同时满足“年龄等于 age 并且 名字等于 name”的学生；
# 只返回 name 这一列，不要 *；
# 用 ? 占位符，两个 ?，元组 (age, name)；
# 用 with 写法；
# 返回 rows。
# 函数外调用 get_names_by_age_and_name(18, "张三")，for 循环打印。
# 提示：select name from students where age=? and name=?，注意 select 后面是 name 不是 *。
# import sqlite3
# def get_names_by_age_and_name(age,name):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select name from students where age=? and name=? ",(age,name,))
#         rows=cursor.fetchall()
#         return rows
# for i in get_names_by_age_and_name(18,"张三"):
#     print(i)
# # 题 2：like + 排序 + 限制 + 计数
# # 写函数 count_names_like(keyword)：
# # 参数是关键字；
# # 查名字里包含 keyword 的学生有多少个；
# # 用 like 和 ? 占位符；
# # 用 with 写法；
# # 返回 rows。
# # 函数外调用 count_names_like("张")，for 循环打印。
# import sqlite3
# def count_names_like(keyword):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select count(*) from students where name like ?",('%'+keyword+'%',))
#         rows=cursor.fetchall()
#         return rows
# for i in count_names_like("张"):
#     print(i)