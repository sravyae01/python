def findgcd(n1,n2,i,hcf):
    if i>n1 or i>n2:
        return hcf
    if n1%i==0 and n2%i==0:
        hcf=i
    return findgcd(n1,n2,(i+1),hcf)

n1=int(input("Enter n1:"))
n2=int(input("Enter n2:"))
res=findgcd(n1,n2,2,1)
print(res)