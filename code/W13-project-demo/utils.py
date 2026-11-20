# def format_name(name):
#     x=name.strip()
#     y=x.capitalize()
#     return y

def parse_student_csv(file_path):
    result_list=[]
    with open(file_path,"r",encoding="utf-8")as f:
        for i in f:
            line=i.strip()
            parts=line.split(",")
        if len(parts)==3:
            student_dict={
                "name":parts[0].strip(),
                "age":int(parts[1]),
                "score":int(parts[2])
            }
            result_list.append(student_dict)
        else:
            print(f"发现异常数据,跳过:{line}")
    return result_list