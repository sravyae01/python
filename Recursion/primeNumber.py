def displayfactor(n):
    countfactor=0

    i=1
    while i*i<=n:
        if n%i==0:
            print(i)
            countfactor+=1
            if i!=n//i:
                print(n//i)
                countfactor+=1
        i+=1
    return countfactor==2
num=int(input("Enter the num:"))
print(f"The factor of {num} is:")
flag=displayfactor(num)
if flag:
    print(f"\n{num} is a prime number")
else:
    print(f"{num} is not a prime number")