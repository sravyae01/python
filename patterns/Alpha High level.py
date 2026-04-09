n=int(input("Enter the num:"))
noc=1
for i in range(1,(n*2)):
    for j in range(1,noc+1):
        print(chr(64+i),end=" ")
    print()
    if i < n:
        noc +=1
    else:
        noc -=1
print("========================")

noc=n
for i in range(1,(n*2)):
    for j in range(noc,(1-1),-1):
        print(chr(96+j),end=" ")
    print()
    if i < n:
        noc -=1
    else:
        noc +=1


