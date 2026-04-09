n=int(input("Enter the number:"))
for i in range(1,(n+1)): #outer loop
    for j in range(1,(i+1)): #inner loop
        print("*",end=" ")
    print()
