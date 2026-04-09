n=int(input("Enter the num:"))
noc=n
for i in range(1,(n*2)):
    for j in range(noc,(1-1),-1):
        print(j,end=" ")
    print()
    if i < n:
        noc -=1
    else:
        noc +=1