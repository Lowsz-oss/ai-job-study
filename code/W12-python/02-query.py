# 先别写完整 02-query.py。只写 check_db.py 的前四步：
# 导入 sqlite3
# 连接 students.db
# 拿游标
# 执行 PRAGMA table_info(students)
# 写到这里停，运行。如果报错，贴完整 Traceback 给我。先不写 fetch 和循环。
# 这样你一次只面对四行，不用背一堆单词。写完这四行，我们再加 fetchall() 和 for。
# 你现在把 check_db.py 写到第 4 步发我，或者把卡住的那一行发我。
import sqlite3
conn=sqlite3.connect("students.db")
cursor=conn.cursor()
cursor.execute("PRAGMA table_info(students)")