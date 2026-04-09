#I/P:s="100a25b3" O/P:128 or ab128
#I/p:s="e45bc200c10" O/P:255 or ebcc255
def sumstrnum(s):
    num,totnum=0,0
    newstr=""
    for i in range(0,len(s)):
        if "0"<=s[i]<="9":
            num=(num*10)+(ord(s[i])-48)
        else:
            if num > 0:
                totnum=totnum+num
                num=0
            newstr +=s[i]
    if num > 0:
        totnum +=num
        num=0
    return newstr+str(totnum)
s=input("Enter the string:")
print("Original array:",s)
res=sumstrnum(s)
print("sum of all num:",res)

