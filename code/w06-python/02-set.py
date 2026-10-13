# scores={1,2,3,3,2,1}
# print(scores)
# print(type(scores))
txt="苹果 香蕉 橘子 橘子 香蕉 苹果"
# test=txt.split()
# print(test)
word=txt.split()
counts={}
for i in word:
    if i in counts:
        counts[i]+=1
    else:
        counts[i]=1
print(counts)
for i in counts:
    print(i,":",counts[i])