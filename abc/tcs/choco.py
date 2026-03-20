array=[1,6,8,9,0,0,7,0]
array2=[]
for i in array:
    if i>0:
        array2.append(i)
count=len(array)-len(array2)
for j in range(count):
    array2.append(0)
    # elif i==0:
    #     array2.append(i)
    # else:
    #     array2.append(i)
print(array2)