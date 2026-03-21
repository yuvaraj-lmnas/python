month= int(input("enter month:"))

if month <=0:
    print("Invalid")
elif month==1:
    print(2000)
elif month <=3:
    print(5000)
elif month <=6:
    print(9000)
else:
    print(15000)