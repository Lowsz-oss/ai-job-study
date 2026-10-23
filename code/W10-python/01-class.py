class Contact:
    def __init__(seif,name,phone):
        seif.name=name
        seif.phone=phone
    def show(seif):
            print(f"姓名：{seif.name},电话：{seif.phone}")
c1=Contact("张三","1389237894")
c1.show()
c2=Contact("李四","1893847894")
c2.show()