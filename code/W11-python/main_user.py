# 新建文件 main_use.py，导入你刚刚写的 my_json_tools。
# 在 main_use.py 里：
# 造一个字典 user = {"name": "小明", "age": 20}
# 调用 my_json_tools.save_to_file(user, "user.json")
# 调用 data = my_json_tools.load_from_file("user.json")
# 打印 data
# 期望输出：
# text
# {'name': '小明', 'age': 20}
import my_json_tools
user={"name":"小明","age":20}
my_json_tools.save_to_file(user,"user.json")
data=my_json_tools.load_from_file("user.json")
print(data)