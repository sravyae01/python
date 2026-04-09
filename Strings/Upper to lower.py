#s="Ab1 Bc" O/P:"ab1 bc"
#WAP to convert all the uppercase to lowercase alphabet along with other characters in a given string
def uppertolower(s):
    newstr=""
    for i in range(0,len(s)):
        if "A" <=s[i]<="z":
            newstr=newstr+chr(ord(s[i])+32)
        else:
            newstr=newstr+s[i]
    return newstr
s=input("Enter the string:")
print("Original str:"+s)
res=uppertolower(s)
print("converted str from upper to lower:"+res)

