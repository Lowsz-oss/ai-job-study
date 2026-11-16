# 准备工作：建库建表（你自己写这步）
# 在 w12_final_exam.py 最上面，写好连接 school.db 和建表（字段 id, name, age, score, class_name）的逻辑。
# 注意：建表语句要用 create table if not exists，然后你自己往里面插 4-6 条数据做备用。写完之后把插入动作注释掉，免得重复跑。
# 第一题：新生报到与数据清洗（考察：insert、delete、update、commit）
# 需求：
# 写一个函数 process_new_students()：
# 插入两个新学生：("小明", 19, 58, "1班") 和 ("小红", 20, 95, "2班")。
# 小明分数不及格，把他的分数修改为 60。
# 假设有个叫 "测试数据" 的脏数据（无论存不存在，你都执行这步），把它从表里删掉。
# 必须 commit()。
import sqlite3
# with(sqlite3.connect("school.db"))as conn:
#     cursor=conn.cursor()
#     cursor.execute(
#         "create table if not exists students(" \
#         "id integer primary key," \
#         "name text," \
#         "age integer," \
#         "score integer," \
#         "class_name text)"
#         )
#     conn.commit()
# def process_new_students(name,age,score,class_name):
#     with(sqlite3.connect("school.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("insert into students (name,age,score,class_name) values (?,?,?,?)",(name,age,score,class_name))
#         conn.commit()
# def update_students(name,score):
#     with(sqlite3.connect("school.db"))as conn:
#             cursor=conn.cursor()
#             cursor.execute("update students set score=? where name=?",(score,name))
#             conn.commit()
# update_students("小明",60)
# def delete_students(name):
#      with(sqlite3.connect("school.db"))as conn:
#              cursor=conn.cursor()
#              cursor.execute("delete from students where name=?",(name,))
#              conn.commit()
# delete_students("小美")
# process_new_students("小明",19,58,"1班")
# process_new_students("小红",20,95,"2班")
# process_new_students("小帅",20,88,"3班")
# process_new_students("小美",18,100,"1班")
# process_new_students("小爱",29,88,"3班")
# process_new_students("测试数据",22,22,"1班")
# def total_students():
#     with(sqlite3.connect("school.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select * from students")
#         rows=cursor.fetchall()
#         return rows
# def delete_students(name):
#      with(sqlite3.connect("school.db"))as conn:
#              cursor=conn.cursor()
#              cursor.execute("delete from students where name=?",(name,))
#              conn.commit()
# delete_students("测试数据")
# for i in total_students():
#     print(i)
# 操作完成后，用 select 查出所有学生，按分数从高到低打印出来。
# 第二题：班级精细统计（考察：group by、聚合、having、order by）
# 需求：
# 写一个函数 class_rank_report()：
# 统计每个班级的总人数（count）、平均分（avg）、最低分（min）。
# 只保留平均分 大于等于 60 的班级（用 having）。
# 按平均分从高到低排序。
# 循环打印：班级: xxx, 人数: xxx, 平均分: xxx, 最低分: xxx。
# def class_rank_report():
#      with(sqlite3.connect("school.db"))as conn:
#         cursor=conn.cursor()
#         cursor.execute("select class_name,count(*),avg(score),min(score) from students group by class_name having avg(score)>=60 order by score desc")
#         rows=cursor.fetchall()
#         return rows
# for i in class_rank_report():
#      print(f"班级:{i[0]},总人数:{i[1]},平均数:{i[2]},最低分:{i[3]}")
# 第三题：定向查询与修改（考察：where 多条件、order by、limit、参数化 ?）
# 需求：
# 写一个函数 find_and_boost_top(target_class, boost_score)：
# 传入班级名（比如 "1班"）和加分值（比如 5）。
# 查出该班级里年龄大于等于 19 岁的所有学生，按分数从高到低排序并打印。
# 写一条 update 语句：把该班级里分数最高的那个人，加上 boost_score 分。（提示：可以用 where class_name=? order by score desc limit 1 配合 update）
# 必须 commit()。
# # 修改后，再次打印该班级所有人（按分数从高到低），看第一名是不是真的变了。
# def find_and_boost_top(target_class,boost_score):
#     with(sqlite3.connect("school.db"))as conn:
#             cursor=conn.cursor()
#             cursor.execute("update students set score=? where class_name=?",(target_class,boost_score))
#             conn.commit()
def num_student(class_name):
    with(sqlite3.connect("school.db"))as conn:
        cursor=conn.cursor()
        cursor.execute("select id,score from students where class_name=? order by score desc limit 1",(class_name,))
        rows=cursor.fetchall()
        return rows
# find_and_boost_top()
for i in num_student("2"):
     print(i)