n=int(input("Enter the num:"))
count=1
for i in range(1,(n+1)):
    for j in range(1,(n+1)):
        print(count,end=" ")
        count +=1
    print()
print("=======================")

incre=1
decre=0
for i in range(1,(n+1)):
    for j in range(1,(n+1)):
        if i%2!=0:
            print(incre,end=" ")
            decre=incre
        else:
            print(decre,end=" ")
            decre -=1
        incre +=1
    print()
    decre=decre+n
print("===============================")

countincre=1
countdecre=0
for i in range(1,(n+1)):
    for j in range(1,(i+1)):
        if i%2!=0:
            print(countincre,end=" ")
            countdecre=countincre
        else:
            print(countdecre,end=" ")
            countdecre -=1
        countincre +=1
    print()
    countdecre=(countdecre+i)+1
    





