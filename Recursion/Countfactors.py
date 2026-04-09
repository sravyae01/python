def factNum(n,i):
    if i>n:
        return
    if n%i==0:
        print(i,end=" ")
    factNum(n,(i+1))

def countFactors(n,i,countFact):
    if i>n:
        return countFact
    if n%i==0:
        countFact+=1
    return countFactors(n,(i+1),countFact)

n=int(input("Enter the number:"))
print(f"the factors of {n} is:")
factNum(n,1)
res=countFactors(n,1,0)
print(f"\n The count of num of factors of {n} is: {res}")
