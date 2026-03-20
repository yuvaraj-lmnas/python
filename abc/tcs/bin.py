n=int(input())
b=bin(n)[2:]
tog=""
for bit in b:
    if bit=="0":
        tog+="1"
    else:
        tog+="0" 
print(tog) #binary 0101
ans=int(tog,2)
print(ans)