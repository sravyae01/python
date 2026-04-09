def countDigits(n,count):
    if n<=0:
        return count
    n=n//10
    count=count+1
    return countDigits(n,count)

def isASN(n,pow,asn,temp):
    if n<=0:
        return asn==temp
    base=n%10
    asn=asn+(base**pow)
    n=n//10
    return isASN(n,pow,asn,temp)

n=int(input("Enter the number:"))
pow=countDigits(n,0)
print(f"The count of digits in {n} is: {pow}")
flag=isASN(n,pow,0,n)
if flag:
    print(f"{n} is an ASN")
else:
    print(f"{n} is not an ASN")    
