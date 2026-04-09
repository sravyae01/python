def factNum(n,i):
    if i * i>n:
        return
    if n%i==0:
        print(i,end=" ")
    factNum(n,(i+1))

def countFactors(n,i,countFact):
    if i*i>n:
        return countFact
    if n%i==0:
        countFact+=1
    return countFactors(n,(i+1),countFact)

def factNum(n,i):
    if i * i > n:
        return
    if n%i==0:
        print(i,end=" ")
        if i !=(n//i):
            print((n//i),end=" ")
    factNum(n,(i+1))

def factNumcountFactors(n,i,countFact):
    if i * i > n:
        return countFact
    if n % i ==0:
        countFact+=1
        if i !=(n//i):
            countFact+=1
    return factNumcountFactors(n,(i+1),countFact)

n=int(input("Enter the number:"))
print(f"the factors of {n} is:")
#factNum(n,1)
res=countFactors(n,1,0)
factNum(n,1)
print(f"\n The count of num of factors of {n} is: {res}")
