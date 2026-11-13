# # 题 1：插入一个学生
# # 写函数 add_student(name, age)：
# # 用 with sqlite3.connect("students.db") as conn:；
# # 拿游标；
# # 执行 insert into students (name, age) values (?, ?)；
# # 传 (name, age)；
# # conn.commit()；
# # 函数外调用 add_student("赵六", 19)。
# # 写完运行。预期：不报错，没输出。
# import sqlite3
# def add_student(name,age):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("insert into students (name,age) values (?,?)",(name,age))
#         conn.commit()
# add_student("赵六",19)
#
# # 题 2：插入后验证
# # 写函数 get_students_by_age(age)：
# # 参数是年龄；
# # 查年龄等于 age 的学生；
# # 用 ? 占位符、with 写法；
# # 返回 rows。
# # 函数外调用：
# # text
# # add_student("赵六", 19)
# # for i in get_students_by_age(19):
# #     print(i)
# # 预期：查出来 ('赵六', 19)，说明题 1 真插进去了。
# def get_students_by_age(age):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students where age=?",(age,))
#         rows=cursor.fetchall()
#         return rows
# for i in get_students_by_age(19):
#     print(i)
# 题 1：插入一个学生
# 写函数 add_student(name, age)：
# 用 with sqlite3.connect("students.db") as conn:；
# 拿游标；
# insert into students (name, age) values (?, ?)；
# 传 (name, age)，顺序别反；
# conn.commit()；
# 函数外调用 add_student("孙七", 21)。
# 写完运行，没报错就行。
# import sqlite3
# def add_student(name,age):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("insert into students (name,age) values (?,?)",(name,age))
#         conn.commit()
# add_student("孙七",21)
# # 题 2：插入后验证
# # 写函数 get_students_by_age(age)：
# # 查年龄等于 age 的学生；
# # where age=?，传 (age,)；
# # with 写法；
# # 返回 rows。
# # 函数外：
# # text
# # add_student("孙七", 21)
# # for i in get_students_by_age(21):
# #     print(i)
# # 预期查出 ('孙七', 21)。
# def get_students_by_age(age):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students where age=?",(age,))
#         rows=cursor.fetchall()
#         return rows
# for i in get_students_by_age(21):
#     print(i)
# # 题 3：插入两个学生，再查一个年龄
# # 写函数 add_student(name, age)，和题 1 一样。
# # 函数外依次调用：
# # text
# # add_student("周八", 23)
# # add_student("吴九", 24)
# # for i in get_students_by_age(23):
# #     print(i)
# # 预期只查出 ('周八', 23)，吴九 不出现，因为查的是 23。
# # 提示：每次调用 add_student 都会单独连接、插入、commit。两个学生分两次调用，不是一次插两个。
# import sqlite3
# def add_student(name,age):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("insert into students (name,age) values (?,?)",(name,age))
#         conn.commit()
# add_student("周八",23)
# add_student("吴九",24)
# def get_students_by_age(age):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students where age=?",(age,))
#         rows=cursor.fetchall()
#         return rows
# for i in get_students_by_age(23):
#     print(i)
# 题 1：查询 + 排序 + 限制 + 函数
# 写函数 get_top_by_age(limit_num)：
# 参数是条数；
# 查 students 表所有学生，按年龄降序排列；
# 只取前 limit_num 条；
# 用 ? 占位符；
# 用 with 写法；
# 返回 rows。
# 函数外调用 get_top_by_age(2)，for 循环打印。
# 提示：order by age desc limit ?，传 (limit_num,)，单元素元组逗号别丢。
# import sqlite3
# def get_top_by_age(limit_num):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students order by age desc limit ?",(limit_num,))
#         rows=cursor.fetchall()
#         return rows
# for i in get_top_by_age(2):
#     print(i)
# 题 2：插入 + 查询验证 + 计数
# 写两个函数：
# add_student(name, age)：插入学生，commit()；
# count_students_by_age(age)：查某年龄有多少学生，count(*)，用 ? 占位符，返回 rows。
# 函数外：
# text
# add_student("测试甲", 30)
# for i in count_students_by_age(30):
#     print(i)
# 预期输出 (1,)，表示年龄 30 的有 1 个。
# 提示：count(*) 返回一行，for 打印出来是 (1,) 这种。
# import sqlite3
# def add_student(name,age):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("insert into students (name,age) values (?,?)",(name,age))
#         conn.commit()
# add_student("测试甲",30)
# def count_students_by_age(age):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select count(*) from students where age=?",(age,))
#         rows=cursor.fetchall()
#         return rows
# for i in count_students_by_age(30):
#     print(i)
# # 题 3：模糊 + 排序 + 函数 + 验证插入
# # 写两个函数：
# # add_student(name, age)：插入学生，commit()；
# # get_students_like(keyword)：查名字里包含 keyword 的学生，按年龄升序，用 like 和 ? 占位符，返回 rows。
# # 函数外：
# # text
# # add_student("测试乙", 31)
# # for i in get_students_like("测试"):
# #     print(i)
# # 预期输出包含 ('测试乙', 31)，可能还有题 2 插入的 ('测试甲', 30)，因为都含“测试”。
# # 提示：like ? 传 ('%'+keyword+'%',)，逗号别丢；order by age 升序。
# import sqlite3
# def add_student(name,age):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("insert into students (name,age) values (?,?)",(name,age))
#         conn.commit()
# def get_students_like(keyword):
#     with(sqlite3.connect("students.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students order by age like ?",('%'+keyword+'%',))
#         rows=cursor.fetchall()
#         return rows
# add_student("测试乙",31)
# for i in get_students_like("测试"):
#     print(i)
import sqlite3
with(sqlite3.connect("students.db"))as conn:
    cursor=conn.cursor()
    cursor.execute("select * from students")
    rows=cursor.fetchall()
for i in rows:
    print(i)