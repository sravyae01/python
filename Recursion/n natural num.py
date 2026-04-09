def dispnum(n):
    if n<=0:
        return n
    return n+dispnum(n-1)

n=int(input("enter a num:"))
res=dispnum(n)
print(f"the sum of n natural num is :{res}")