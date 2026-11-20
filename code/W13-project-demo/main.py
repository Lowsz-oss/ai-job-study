from utils import parse_student_csv
test_file="students.csv"
result=parse_student_csv(test_file)
for i in result:
    print(i)