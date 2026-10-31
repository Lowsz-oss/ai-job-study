import sqlite3
conn=sqlite3.connect("students.db")
cursor=conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS students (name TEXT, age INTEGER)")
cursor.execute("INSERT INTO students (name, age) VALUES ('张三', 18)")
cursor.execute("INSERT INTO students (name, age) VALUES ('李四', 20)")
conn.commit()
conn.close()
print("数据插入成功")