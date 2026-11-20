# 第一题：全链路数据清洗与汇总（增删改查 + 排序）
# 背景：你刚接手一个烂摊子数据库，需要清理并用代码进行第一次汇总。
# 要求：
# 写函数 boss_task1_add_and_clean()：
# 先往 students 表插入一条新数据："测试狂人"，年龄 19，分数 59，班级 "3"。
# 然后，删除名字叫 "测试甲" 的所有数据。
# 接着，把班级 "3" 里所有不及格（score < 60）的学生分数修改为 60。
# 必须 commit()。
# 在同文件写另一个函数 boss_task1_show()：
# 查询所有学生信息，按分数从高到低排序；分数相同的，按年龄从小到大排序。
# 循环打印输出：姓名: xxx, 班级: xxx, 分数: xxx。
import sqlite3
# def boss_task1_add_and_clean(name,age,score,class_name):
#     with(sqlite3.connect("students1.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("insert into students (name,age,score,class_name) values (?,?,?,?)",(name,age,score,class_name))
#         conn.commit()
# def delete_students(name):
#     with(sqlite3.connect("students1.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("delete from students where name=?",(name,))
#         conn.commit()
# def total_students():
#     with(sqlite3.connect("students1.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students order by score desc,age asc")
#         rows=cursor.fetchall()
#         return rows
# def update_students(class_name,score):
#     with(sqlite3.connect("students1.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("update students set score=? where class_name=? and score<60",(score,class_name))
#         conn.commit()
# update_students(60,"3")
# delete_students("测试狂人")
# boss_task1_add_and_clean("测试狂人",19,59,"3")
# for i in total_students():
#     print(f"id:{i[0]},名字:{i[1]},年龄:{i[2]},分数:{i[3]},班级:{i[4]}")
# 第二题：班级大阅兵（GROUP BY + 聚合 + HAVING）
# 背景：班主任要开年级大会，需要你把各班的底细摸清楚。
# 要求：
# 写函数 boss_task2_class_stats()：
# 按班级（class_name）进行分组。
# 统计每个班的：
# 总人数（count(*)）
# 平均分（avg(score)）
# 最高分（max(score)）
# 最低分（min(score)
# 过滤条件：只保留平均分大于等于 70 的班级（用 having）。
# 按平均分从高到低排序（order by avg(score) desc）。
# 循环打印输出：班级: xxx, 人数: xxx, 最高分: xxx, 平均分: xxx。
# def boss_task2_class_stats():
#     with(sqlite3.connect("students1.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select class_name,count(*),avg(score),max(score),min(score) from students group by class_name having avg(score)>=70 order by avg(score) desc")
#         rows=cursor.fetchall()
#         return rows
# for i in boss_task2_class_stats():
#     print(f"班级:{i[0]},总人数:{i[1]},最高分:{i[3]},平均分:{i[2]},最低分:{i[4]}")
# 第三题：精准狙击（多条件 + 子查询思维）
# 背景：你要揪出那些“偏科”或者“未达标”的学生。
# 要求：
# 写函数 boss_task3_top_and_bottom(class_name)：
# 传入一个 class_name（比如 "2"）。
# 查询 1：查出这个班里分数最高的那个人，打印：[最高分代表] 姓名: xxx, 分数: xxx。（用 order by score desc limit 1 实现，不许用 max 聚合函数）
# 查询 2：查出这个班里分数最低的那个人，打印：[垫底选手] 姓名: xxx, 分数: xxx。（用 order by score asc limit 1 实现）
# 查询 3：查出这个班里年龄大于 19 岁的所有人，按分数降序排，打印列表。（用 where ... and）
# def boss_task3_top_and_bottom(class_name):
#     with(sqlite3.connect("students1.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select class_name,max(score),name,score from students group by where class_name=? order by score desc limit 1",(class_name,))
#         rows=cursor.fetchall()
#         return rows
# for i in boss_task3_top_and_bottom("3"):
#     print(f"[最高分数代表] 姓名:{i[2]},分数:{i[3]}")
