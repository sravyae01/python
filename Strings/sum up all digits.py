#I/P:s="1A5bb3" O/P:9 or O/P:Abb9
#I/P:s="9ab65c" O/P:20 or O/P:abc20
#WAP to sum up all the individual digits present in a given string
def sumdigits(s):
    sum=0
    for i in range(0,len(s)):
        if "0"<=s[i]<="9":
            sum +=(ord(s[i])-48)
    return sum

def sumdigitsStr(s):
    sumdig=0
    newstr=""
    for i in range(0,len(s)):
        if "0"<=s[i]<="9":
            sumdig +=(ord(s[i])-48)
        else:
            newstr +=s[i]
    return newstr+str(sumdig)
s=input("Enter the string:")
print("Original string:",s)
res=sumdigits(s)
res1=sumdigitsStr(s)
print("The sum of all the digits in the given num is:",res)

#OR to print sum and alphabets together
def sumdigits(s):
    sumdig=0
    newstr=""
    for i in range(0,len(s)):
        if "0"<=s[i]<="9":
            sumdig +=(ord(s[i])-48)
        else:
            newstr +=s[i]
    return newstr+str(sumdig)
s=input("Enter the string:")
print("Original string:",s)
res=sumdigits(s)
print("The sum of all the digits in the given num is:",res)


