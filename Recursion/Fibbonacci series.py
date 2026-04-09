def fibbonacci(n1,n2,pos):
    if pos<=0:
        return
    print(n1,end=" ")
    fibbonacci(n2,(n1+n2),(pos-1))

pos=int(input("Enter the value:"))
fibbonacci(0,1,pos)
# print(res)