# 备
# 表 students：id 主键、name、age、score、class_name。
# 假设库已干净。 如果还脏，先跑 select * from students 贴出来。
# 第 1 题：order by 降序
# 写一个函数 query_by_score_desc()，查出所有学生，按分数从高到低排，返回结果，循环打印。
# 必须用 order by ... desc
# 贴代码 + 输
import sqlite3
# def query_by_score_desc():
#     with(sqlite3.connect("students1.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students order by score desc")
#         rows=cursor.fetchall()
#         return rows
# for i in query_by_score_desc():
#     print(i)
# 第 2 题：order by 多列
# 写一个函数 query_by_age_name()，按年龄从小到大排，年龄相同按姓名排，返回结果，循环打印。
# 提示：order by age asc, name asc 或简写
# def query_by_age_name():
#     with(sqlite3.connect("students1.db"))as conn:
#             cursor=conn.cursor()
#             cursor.execute("select * from students order by age asc,name asc")
#             rows=cursor.fetchall()
#             return rows
# for i in query_by_age_name():
#      print(i)
# 贴代码 + 输出
# 第 3 题：group by 统计人数
# 写一个函数 count_by_class()，按班级统计人数，返回结果，循环打印。
# 必须用 group by class_name + count(*)
# 每行输出“班级 - 人数”
# # 贴代码 + 输出
# def count_by_class():
#     with(sqlite3.connect("students1.db"))as conn:
#                 cursor=conn.cursor()
#                 cursor.execute("select class_name,count(*) from students group by class_name")
#                 rows=cursor.fetchall()
#                 return rows
# for i in count_by_class():
#         print(i)
# 第 4 题：group by 平均分和最高分
# 写一个函数 stats_by_class()，按班级统计平均分和最高分，返回结果，循环打印。
# 必须用 avg(score)、max(score)
# 每行输出“班级 - 平均分 - 最高分”
# 贴代码 + 输出
# def stats_by_class():
#     with(sqlite3.connect("students1.db"))as conn:
#                 cursor=conn.cursor()
#                 cursor.execute("select class_name,avg(score),max(score) from students group by class_name")
#                 rows=cursor.fetchall()
#                 return rows
# for i in stats_by_class():
#         print(i)
# 第 5 题：按条件统计数量
# 写一个函数 count_age_gt(age_limit)，统计年龄大于给定值的学生人数，返回一个数字，打印。
# 必须用 count(*) + where age > ?
# 参数化，? 传 age_limit
# 贴代码 + 输出
# def count_age_gt(age_limit):
#     with(sqlite3.connect("students1.db"))as conn:
#                 cursor=conn.cursor()
#                 cursor.execute("select count(*) from students where age>?",(age_limit,))
#                 rows=cursor.fetchall()
#                 return rows
# for i in count_age_gt(18):
#         print(i)
# 第 6 题：组合
# 写一个函数 top_score_by_class(class_name)，查指定班级里分数最高的学生，返回那一行，打印。
# 先 where class_name = ?，再 order by score desc，再 limit 1
# limit 1 是“只取第一条”，这个你之前没学过，我在这里告诉你用法，不算超纲：limit 1 放在 order by 后面
# 贴代码 + 输出
# 规矩
# 全小写
# 每写完一题，先自己跑，贴代码 + 输出，再下一题
# 报错就按“报错原文 + 你写的代码 + 你试过什么”发
# 不许一次全贴，一题一题来
# 先做第 1 题，贴代码 + 输出。
# 按照班级分组
def top_score_by_class(class_name):
    with(sqlite3.connect("students1.db"))as conn:
        cursor=conn.cursor()
        cursor.execute("select * from students where class_name=? order by score desc limit 1",(class_name,))
        rows=cursor.fetchall()
        return rows
for i in top_score_by_class("1"):
    print(i)