# # 先别写完整 02-query.py。只写 check_db.py 的前四步：
# # 导入 sqlite3
# # 连接 students.db
# # 拿游标
# # 执行 PRAGMA table_info(students)
# # 写到这里停，运行。如果报错，贴完整 Traceback 给我。先不写 fetch 和循环。
# # 这样你一次只面对四行，不用背一堆单词。写完这四行，我们再加 fetchall() 和 for。
# # 你现在把 check_db.py 写到第 4 步发我，或者把卡住的那一行发我。
# import sqlite3
# conn=sqlite3.connect("students.db")
# cursor=conn.cursor()
# cursor.execute("select * from students")
# rows=cursor.fetchall()
# for i in rows:
#     print(i)
# cursor.close()
# conn.close()
# import sqlite3
# conn=sqlite3.connect("students.db")
# cursor=conn.cursor()
# cursor.execute("select count(*) from students")
# rows=cursor.fetchall()
# for i in rows:
#     print(i)
# cursor.close()
# conn.close()
# import sqlite3
# conn=sqlite3.connect("students.db")
# cursor=conn.cursor()
# cursor.execute("select name from students")
# rows=cursor.fetchall()
# 练习任务
# 新建一个文件，或者在你现有文件里，把 SQL 换成：
# text
# select * from students where age = 18
# 其他八行骨架不动：连接 → 游标 → execute → fetchall → for 打印 → 关游标 → 关连接。
# 运行后：
# 成功：贴输出；
# 报错：贴完整 Traceback 原文。
# 注意 where age = 18 里 = 两边有空格，18 是数字不用引号。如果按名字查，'张三' 要加单引号。
# 先练这一条，跑通再往下加
# import sqlite3
# conn=sqlite3.connect("students.db")
# cursor=conn.cursor()
# cursor.execute("select * from students where age=18")
# rows=cursor.fetchall()
# for i in rows:
#     print(i)
# cursor.close()
# conn.close()
# 现在做一个小对比练习
# 把 SQL 换成：
# text
# select name from students where age = 18
# 这次只查 name 列，条件还是年龄 18。预期输出应该是：
# text
# ('张三',)
# ('张三',)
# 注意：只查一列时，每行是单元素元组，后面有个逗号，比如 ('张三',)，这是正常的，不是语法错误。
# 运行后贴输出。如果报错，贴完整 Traceback
# import sqlite3
# conn=sqlite3.connect("students.db")
# cursor=conn.cursor()
# cursor.execute("select * from students order by age")
# rows=cursor.fetchall()
# for i in rows:
#     print(i)
# cursor.close()
# conn.close()
# 现在出 2 道复习题，只考昨天内容
# 题 1：查出所有年龄等于 20 的学生，打印出来。
# 题 2：按年龄降序排列，只取第 1 条，打印出来。
# 要求：
# 用八行骨架；
# 查询不写 commit()；
# for 循环里只打印，不要写 return None；
# 两道题都跑通才算过。
# 写完运行，按铁律反馈：
# 成功：贴两题输出；
# 报错：完整 Traceback 原文 + 你写的那几行 + 已试过什么。
# 先写题 1，跑通再写题 2。
# import sqlite3
# conn=sqlite3.connect("students.db")
# cursor=conn.cursor()
# cursor.execute("select * from students where age=20")
# rows=cursor.fetchall()
# for i in rows:
#     print(i)
# cursor.close()
# conn.close()
# import sqlite3
# conn=sqlite3.connect("students.db")
# cursor=conn.cursor()
# cursor.execute("select * from students where name like '张%'")
# rows=cursor.fetchall()
# for i in rows:
#     print(i)
# cursor.close()
# conn.close()
# 题 1：条件 + 排序
# 查出所有年龄等于 20 的学生，按年龄降序排列，打印全部结果。
# 提示：where 和 order by 可以一起用，顺序是 where 在前，order by 在后。
# import sqlite3
# conn=sqlite3.connect("students.db")
# cursor=conn.cursor()
# cursor.execute("select * from students where age=20 order by age desc")
# rows=cursor.fetchall()
# for i in rows:
#     print(i)
# cursor.close()
# conn.close()
# # 题 2：指定列 + 多条件
# # 只查出 name 这一列，条件是年龄等于 18 并且 名字叫张三。
# # 提示：select 后面写列名，不要写 *；and 连接两个条件。
# import sqlite3
# conn=sqlite3.connect("students.db")
# cursor=conn.cursor()
# cursor.execute("select * from students where age=18 and name='张三'")
# rows=cursor.fetchall()
# for i in rows:
#     print(i)
# cursor.close()
# conn.close()
# # 题 3：模糊 + 限制
# # 查出所有姓张的学生，按年龄降序排列，只取第 1 条。
# # 提示：like、order by、limit 可以组合，顺序是 where → order by → limit。
# # 三道题都写在同一套八行骨架里，一题一个文件，或者一题跑一次。写完运行，按铁律反馈：
# # 成功：贴每道题的输出；
# # 报错：完整 Traceback 原文 + 你写的那几行 + 已试过什么。
# # 先写题 1，跑通再写题 2。
# import sqlite3
# conn=sqlite3.connect("students.db")
# cursor=conn.cursor()
# cursor.execute("select * from students where name like '张%' order by age desc limit 1")
# rows=cursor.fetchall()
# for i in rows:
#     print(i)
# cursor.close()
# conn.close()
# 题 1
# 查出所有年龄等于 18 的学生，只显示 name 这一列。
# 提示：where 筛行，select name 只取名字列。
# import sqlite3
# conn=sqlite3.connect("students.db")
# cursor=conn.cursor()
# cursor.execute("select name from students where age=18")
# rows=cursor.fetchall()
# for i in rows:
#     print(i)
# cursor.close()
# conn.close()
# 题 2
# 查出年龄等于 18 或者 年龄等于 20 的学生，按年龄升序排列，只取前 2 条。
# 提示：or 连接条件，order by age 升序，limit 2 放最后。
# import sqlite3
# conn=sqlite3.connect("students.db")
# cursor=conn.cursor()
# cursor.execute("select * from students where age=18 or age=20 order by age limit 2")
# rows=cursor.fetchall()
# for i in rows:
#     print(i)
# cursor.close()
# conn.close()
# 题 3
# 查出名字里包含“三”的学生，只显示 name 和 age 两列，按年龄降序排列。
# 提示：like '%三%' 是包含“三”；select name, age 两列用逗号隔开。
# 三道题分开写、分开跑，不要混在一个文件里。写完运行，按铁律反馈：
# 成功：贴每题输出；
# 报错：完整 Traceback 原文 + 你写的那几行 + 已试过什么。
# 先写题 1，跑通再写题 2。
import sqlite3
conn=sqlite3.connect("students.db")
cursor=conn.cursor()
cursor.execute("select name,age from students where name like '%三%' order by age desc")
rows=cursor.fetchall()
for i in rows:
    print(i)
cursor.close()
conn.close()
