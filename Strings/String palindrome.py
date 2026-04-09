#A string is said to be palindrome if and only if it has the same characters while traversing in forward and backward direction or by ignoring the latter casing,special symbols and spaces.
def strpalindromefilterations(s):
    nstr=""
    for i in range(0,len(s)):
        if "A"<=s[i]<="Z":
            nstr=nstr+chr(ord(s[i])+32)
        elif ("a" <=s[i] <="z") or ("0" <=s[i] <="9"):
            nstr=nstr+s[i]
    return nstr
def isstrpalindrome(s):
    s=strpalindromefilterations(s)
    left,right=0,len(s)-1
    while left < right:
        if s[left] !=s[right]:
            return False
        left +=1
        right -=1
    return True
s=input("Enter the string:")
print("Original array:",s)
flag=isstrpalindrome(s)
if flag:
    print("palindrome")
else:
    print("not palindrome")

