def reverseNum(n,rev,temp):
    if n<=0:
        return rev == temp
    rem=n%10
    rev=(rev*10)+rem
    n=n//10
    return reverseNum(n,rev,temp)

n=int(input("Enter a number"))
flag=reverseNum(n,0,n)
if flag:
    print(f"{n} is an integer palindrome")
else:
    print(f"{n} is not an integer palindrome")