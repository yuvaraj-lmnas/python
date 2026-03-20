min=int(input("min:"))
max=int(input("max:"))

for i in range(min,max+1):
    if str(i) == str(i)[::-1]:
        print(i,end=" ")