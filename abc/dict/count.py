arr= [1, 2, 2, 3, 1]
# Output: {1: 2, 2: 2, 3: 1}

d={}
for num in arr:
    if num in d:
        d[num]+=1
    else:
        d[num]=1
print(d)