def findhcf(n1,n2):
    if n1==0:
        return n2
    if n1<n2:
        n1,n2=n2,n1
    return findhcf((n1%n2),n2)

n1=int(input("Enter n1:"))
n2=int(input("Enter n2:"))
res=findhcf(n1,n2)
print(res)
