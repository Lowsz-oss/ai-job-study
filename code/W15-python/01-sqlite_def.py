import sqlite3

DB_PATH = "company.db"

def get_name(emp_id: str) -> str:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM employees WHERE id = ?", (emp_id,))
        row = cursor.fetchone()
        return row[0] if row else "无"

def get_department(emp_id: int) -> str:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT department FROM employees WHERE id = ?", (emp_id,))
        return cursor.fetchone()[0]

def count_by_department(dept: str = None) -> int:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        if dept is None:
            cursor.execute("SELECT COUNT(*) FROM employees")
        else:
            cursor.execute("SELECT COUNT(*) FROM employees WHERE department = ?", (dept,))
        return cursor.fetchone()[0]

def get_all_names() -> list[tuple]:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM employees")
        return [row[0] for row in cursor.fetchall()]

def update_department(name: str, dept: str) -> bool:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE employees SET department = ? WHERE name = ?", (dept, name))
        conn.commit()
        return cursor.rowcount

def get_employee(emp_id: int) -> tuple:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM employees WHERE id = ?", (emp_id,))
        return cursor.fetchone()