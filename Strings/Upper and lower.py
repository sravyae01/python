def uppertolower(s):
    newstr=""
    for i in range(0,len(s)):
        if "a"<=s[i]<="z":
            newstr=newstr+chr(ord(s[i])-32)
        elif "A"<=s[i]<="z":
            newstr=newstr+chr(ord(s[i])+32)
        else:
            newstr=newstr+s[i]
    return newstr
s=input("Enter the string:")
print("Original str:",s)
res=uppertolower(s)
print("converted string",res)
