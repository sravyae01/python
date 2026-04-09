def ishappyn(n):
    if n==1:
        return True
    elif n==4:
        return False
    sum=0
    while n>0:
        base=n%10
        sum=sum+(base*base)
        n=n//10

    return  ishappyn(sum)

n=int(input("enter a num:"))
res=ishappyn(n)
print(res)

def sumnum(n):
    if n==0:
        return 0
    return n%10+sumnum(n//10)

n=int(input("enter the num:"))
res=sumnum(n)
print(res)