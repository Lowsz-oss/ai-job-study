# 题 1
# 写一个函数，接收名字和字符串形式的年龄。要求：
# 字符串转不成数字时，程序不能崩，要接住；
# 转成功就插入数据库，插入时如果违反约束，程序也不能崩，要接住；
# 成功返回成功，失败返回失败。
# 调用三次：正常年龄、非数字字符串、重复名字。外面打印三次返回值。
import sqlite3
with(sqlite3.connect("primaey_keys.db"))as conn:
    cursor=conn.cursor()
    cursor.execute(
        "create table if not exists students (" \
        "id integer primary key," \
        "name text," \
        "age integer)"
    )
    conn.commit()
    cursor.close()
def add_student(name,age_int):
    try:
        age=age_int
    except ValueError:
        return False
    try:
        with(sqlite3.connect("primary_keys.db"))as conn:
            cursor=conn.cursor()
            cursor.execute("insert into students (name,age) values (?,?)",(name,age))
            conn.commit()
            return True
    except sqlite3.IntegrityError:
        return False
print(add_student("张三","20"))
print(add_student("李四","abc"))
print(add_student("王五",""))
# 题 2
# 写一个函数，自己指定编号插入学生。要求：
# 编号重复时，程序不能崩，要接住；
# 成功打印成功，失败打印失败。
# 调用两次，两次编号相同，名字不同。
# 题 3
# 写一个菜单外的独立函数，接收年龄字符串。要求：
# 转不成数字时，程序不能崩，要接住，并返回失败；
# 转成功时，打印转换后的年龄并返回成功。
# 调用两次：一次正常数字字符串，一次非数字字符串。外面打印两次返回值。
# 三题分开写、分开跑。报错带三样：完整 Traceback、最小复现代码、已试过什么。