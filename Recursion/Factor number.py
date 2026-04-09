def factNum(n,i):
    if i>n:
        return 
    if n%i==0:
        print(i,end=" ")
    factNum(n,(i+1))

n=int(input("Enter the number:"))
print(f"the factors of {n} is:")
factNum(n,1)