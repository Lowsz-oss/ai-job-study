# 现在做靶向题 3（专治 json.dump 参数写反）
# 题目：
# 造一个字典：my_dict = {"name": "张三"}
# 用 with open("test.json", "w") as f: 打开文件。
# 故意写反参数：json.dump(f, my_dict)
# 运行，把报错原文贴给我。
# 写，跑，贴报错。 我要看看 Python 怎么骂你。
import json
my_dict={"name":"张三"}
with open("test.json","w",encoding="utf-8")as f:
    json.dump(my_dict,f,ensure_ascii=False)