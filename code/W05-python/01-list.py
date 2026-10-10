# names=["苹果","香蕉","橘子"]
# names.append("西瓜")
# print(names)
# names[0]="草莓"
# print(names)
# names.remove("香蕉")
# print(names)
# print(names[2])
# 第一题
# python
# fruits = ["苹果", "香蕉", "橘子"]
# 要求：
# 在末尾加 "西瓜"
# 打印列表
# 把第一个元素改成 "草莓"
# 打印列表
# 删掉 "香蕉"
# 打印列表
# fruits=["苹果","香蕉","橘子"]
# fruits.append("西瓜")
# print(fruits)
# fruits[0]="草莓"
# print(fruits)
# fruits.remove("香蕉")
# print(fruits)
# # 第二题
# # python
# # nums = [10, 20, 30, 40, 50]
# # 要求：
# # 打印 30
# # 打印最后一个元素
# # 把 20 改成 200
# # 打印整个列表
# nums=[10,20,30,40,50]
# print(nums[2])
# print(nums[-1])
# nums[1]=200
# print(nums)
# num=[10,20,30,40,50]
# print(len(num))
# print(num[1:4])
# print(num[3:])
# print(num[:2])
# 第一题：
# python
# letters = ["a", "b", "c", "d", "e", "f"]
# # 要求：
# # 打印列表长度
# # 打印前三个元素（切片） 
# # 打印后两个元素（切片）
# print(len(letters))
# print(letters[:3])
# print(letters[-2:])
# # 第二题：
# # python
# nums = [1, 2, 3, 4, 5, 6, 7, 8]
# # 要求：
# # 打印 [3, 4, 5]
# # 打印 [6, 7, 8]
# # 打印 [1, 2, 3, 4, 5]
# print(nums[2:5])
# print(nums[-3:])
# print(nums[:5])
# num=["苹果","香蕉","橘子"]
# for i in num:
#     print(i)
# 第一题：
# # python
# nums = [10, 20, 30, 40, 50]
# # 用 for 遍历，依次打印每个元素。
# for i in nums:
#     print(i)
# # 第二题：
# # python
# names = ["张三", "李四", "王五"]
# # 用 for 遍历，打印每个名字，后面加 "你好"，比如 张三 你好。
# for i in names:
#     print(f"你好{i}")
# nums = [3, 1, 4, 1, 5, 9, 2, 6]
# nums.sort()
# print(nums)
# nums.sort(reverse=True)
# print(nums)
# 第一题：
# python
scores = [88, 95, 72, 100, 63]
# 要求：
# 升序排序，打印
# 降序排序，打印
scores.sort()
print(scores)
scores.sort(reverse=True)
print(scores)
# 第二题：
# python
words = ["banana", "apple", "cherry", "date"]
# 要求：
# 升序排序，打印
# 打印排序后的第一个元素
words.sort()
print(words)
words.sort(reverse=True)
print(words[-1])