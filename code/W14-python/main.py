import streamlit as st
import os
import json
import sqlite3
from openai import OpenAI
from dotenv import load_dotenv

# ================= 1. 网页基础设置 =================
st.set_page_config(page_title="AI数据管家", page_icon="🤖", layout="wide")
st.title("🤖 网页版企业 AI 数据管家")
st.caption("基于大模型 Function Calling 的智能数据库查询系统")

# ================= 2. 初始化大模型 =================
load_dotenv()
api_key = os.getenv("DASHSCOPE_API_KEY")
if not api_key:
    try:
        api_key = st.secrets["DASHSCOPE_API_KEY"]
    except Exception:
        pass

client = OpenAI(
    api_key=api_key,
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

# ================= 3. 数据库路径与自动初始化 =================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "company.db")

def init_db()->None:
    """初始化数据如果没有表则建表，如果没有数据则插入数据。"""
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            create table if not exists employees(
                id integer primary key, name text, department text,
                salary integer, hire_date text
            )
        """)
        cursor.execute("select count(*) from employees")
        if cursor.fetchall()[0][0] == 0:
            cursor.execute("insert into employees (name, department, salary, hire_date) values ('张三', 'Tech', 15000, '2022-01-10')")
            cursor.execute("insert into employees (name, department, salary, hire_date) values ('李四', 'Sales', 12000, '2021-05-15')")
            cursor.execute("insert into employees (name, department, salary, hire_date) values ('王五', 'Tech', 18000, '2023-02-20')")
            cursor.execute("insert into employees (name, department, salary, hire_date) values ('赵六', 'HR', 9000, '2020-11-01')")
            conn.commit()
init_db()

# ================= 4. 本地工具函数 =================
# 👇 修改1：函数名改为 query_employee_data
def query_employee_data(sql:str)->str:
    """执行传入的SQL查询并返回字符串格式的结果。查询不到返回提示语，报错返回错误信息。"""
    try:
        sql = sql.replace("```sql", "").replace("```", "").strip()
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(sql)
            rows = cursor.fetchall()
            if not rows:
                return "没有找到符合条件的数据。"
            return str(rows)
    except Exception as e:
        return f"数据库报错了:{e}"

def insert_employee_data(name:str, department:str, salary:int, hire_date:str)->str:
    """主要功能是新增数据。名字是字符串类型，部门属于字符串类型，工资属于整数类型，日期也是属于字符串类型。添加成功提示成功，添加失败返回报错信息"""
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute("insert into employees (name, department, salary, hire_date) values (?, ?, ?, ?)",
                           (name, department, salary, hire_date))
            conn.commit()
            return f"成功招聘新员工: {name}!"
    except Exception as e:
        return f"招聘失败:{e}"

# 👇 修改2：函数名改为 update_employee_data
def update_employee_data(name:str, new_salary:int|None=None, new_department:str|None=None)->str:
    """修改员工信息，可以修改薪资和部门。薪资用的是整数类型，部门是字符串类型。薪资和部门默认是None，表示不修改。更新成功返回提示语，报错返回错误信息。"""
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            if new_salary is not None:
                cursor.execute("UPDATE employees SET salary = ? WHERE name = ?", (new_salary, name))
            if new_department is not None:
                cursor.execute("UPDATE employees SET department = ? WHERE name = ?", (new_department, name))
            conn.commit()
            if cursor.rowcount==0:
                return "修改失败，没有找到该员工。"
            return f"成功更新员工 {name} 的信息!"
    except Exception as e:
        return f"更新失败:{e}"

# 👇 修改3：函数名改为 delete_employee_data
def delete_employee_data(name:str)->str:
    """主要功能是删除员工。姓名属于字符串类型。执行成功提示成功，执行失败返回失败信息，查无此人会返回提示语。"""
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM employees WHERE name = ?", (name,))
            conn.commit()
            if cursor.rowcount==0:
                return "删除失败，没有找到该员工。"
            return f"成功解雇员工: {name}!"
    except Exception as e:
        return f"解雇失败:{e}"

# ================= 5. 工具说明书 =================
tools = [
    {
        "type": "function",
        "function": {
            "name": "query_employee_data", 
            "description": "查询员工数据。表名是employees,列名有:id,name,department,salary,hire_date。技术部是Tech，销售部是Sales，人事部是HR。",
            "parameters": {
                "type": "object",
                "properties": {
                    "sql": {"type": "string", "description": "要执行的SQL查询语句"}
                },
                "required": ["sql"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "insert_employee_data",
            "description": "新增员工",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "department": {"type": "string"},
                    "salary": {"type": "integer"},
                    "hire_date": {"type": "string"}
                },
                "required": ["name", "department", "salary", "hire_date"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "update_employee_data",
            "description": "修改员工信息",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"},
                    "new_salary": {"type": "integer"},
                    "new_department": {"type": "string"}
                },
                "required": ["name"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "delete_employee_data",
            "description": "删除员工",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {"type": "string"}
                },
                "required": ["name"]
            }
        }
    }
]

# ================= 6. 网页记忆管理 =================
# ================= 6. 网页记忆管理 =================
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "你是一个企业AI数据管家，负责帮助用户查询和管理员工数据库。请根据用户的请求生成相应的SQL语句，并调用相应的函数来执行操作。"}
    ]

# 1. 先把所有的历史记录显示出来
for msg in st.session_state.messages:
    if msg["role"] in ["user", "assistant"]:
        st.chat_message(msg["role"]).write(msg["content"])

# ================= 7. 核心逻辑 =================
# 2. 接收输入
if user_input := st.chat_input("请输入您的问题或请求:"):
    
    # 3. 【关键】接收到了立刻把用户的话显示出来，并存进记忆
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    # 4. 开始呼叫 AI
    with st.spinner("AI数据管家正在思考..."):
        completion = client.chat.completions.create(
            model="qwen3.7-flash",
            messages=st.session_state.messages,
            tools=tools,
            temperature=0.2,
        )
        response_message = completion.choices[0].message

        if response_message.tool_calls:
            tool_call = response_message.tool_calls[0]
            function_name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)

            if function_name == "query_employee_data":
                result = query_employee_data(arguments["sql"])
            elif function_name == "insert_employee_data":
                result = insert_employee_data(arguments["name"], arguments["department"], arguments["salary"], arguments["hire_date"])
            elif function_name == "update_employee_data":
                result = update_employee_data(arguments["name"], arguments.get("new_salary"), arguments.get("new_department"))
            elif function_name == "delete_employee_data":
                result = delete_employee_data(arguments["name"])
            else:
                result = "未知工具"

            # 存回记忆
            st.session_state.messages.append(response_message.model_dump())
            st.session_state.messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": result
            })

            # 第二次请求，让 AI 总结
            final_completion = client.chat.completions.create(
                model="qwen3.7-flash",
                messages=st.session_state.messages
            )
            ai_reply = final_completion.choices[0].message.content
        
        else:
            ai_reply = response_message.content
        
        # 5. 【关键】把 AI 的回复显示出来，并存入记忆
        st.session_state.messages.append({"role": "assistant", "content": ai_reply})
        with st.chat_message("assistant"):
            st.write(ai_reply)