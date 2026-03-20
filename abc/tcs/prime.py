# min=int(input())
# max=int(input())

# for num in range(min,max+1):
#     if num <=1:
#         continue
#     for i in range(2,int(num**0.5)+1):
#         if num%i==0:
#             break
#     else:
#         print(num, end=" ")

n=int(input())

if n <=1:
    print("not prime")

    for i in range(2,int(n**0.5)+1):
        if n % i ==0:
            print("not prime")
else:
    print("prime")

