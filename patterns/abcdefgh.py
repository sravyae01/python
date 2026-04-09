n=int(input("Enter the num:"))
count=1
for i in range(1,(n+1)):
    for j in range(1,(n+1)):
        print(chr(96+count),end=" ")
        count +=1
        if count>26:
            count=1
    print()