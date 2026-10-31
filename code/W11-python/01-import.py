# import random
# import json
# print(random.randint(1,10))
# data={"name":"张三","age":20}
# json_str=json.dumps(data,ensure_ascii=False)
# print(json_str)
# print(type(json_str))
import json
data={"name":"张三","age":20}
with open("data.json","w",encoding="utf-8")as f:
    json.dump(data,f,ensure_ascii=False)
with open("data.json","r",encoding="utf-8")as f:
    datas=json.load(f)
print(datas)
print(type(datas))