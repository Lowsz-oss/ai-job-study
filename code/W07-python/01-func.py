# def add(a,b):
#     print(a+b)
# add(3,7)
# add(8,2)
# add(192,435)
# def f1(a,b):
#     print(a+b)
# def f2(a,b):
#     return(a+b)
# x=f1(3,5)
# print("x是:",x)
# y=f2(3,5)
# print("y是:",y)
# def score(num):
#     if num<0:
#         return "负数"
#     print("这行在return后面")
#     return "非负数"
# print(score(-5))
# print("---")
# print(score(5))
# def score(num):
#     if num>0:
#         return "正数"
#     elif num==0:
#         return "零"
#     else:
#         return "负数"
# print(score(3))
# print(score(0))
# print(score(-1))
def f1(a,b):
    print(a+b)
def f2(a,b):
    print(a+b)
    return a+b
f1(3,5)
print("---")
print(f2(3,5))