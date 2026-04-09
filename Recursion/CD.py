def countDigits(n,count):
    if n<=0:
        return count
    n=n//10
    count=count+1
    return countDigits(n,count)
n=int(input("Enter a number:"))
res=countDigits(n,0)
print(f"The count of digits in {n} is: {res}")
