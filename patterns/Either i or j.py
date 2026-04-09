n=int(input("Enter the num:"))
for i in range(1,(n+1)):
    for j in range(1,n+1):
        if i < j:
            print(j,end=" ")
        else:
            print(i,end=" ")
    print()
print("===========================")

for i in range(n,1-1,-1):
    for j in range(n,1-1,-1):
        if i < j:
            print(j,end=" ")
        else:
            print(i,end=" ")
    print()
print("========================")

for i in range(1,(n+1)):
    for j in range(1,(n+1)):
        if i > j:
            print(j,end=" ")
        else:
            print(i,end=" ")
    print()
print("=======================")

for i in range(n,1-1,-1):
    for j in range(n,1-1,-1):
        if i > j:
            print(j,end=" ")
        else:
            print(i,end=" ")
    print()
print("========================")