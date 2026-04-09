def generateoccstr(s):
    ascii=[0]*26
    occ=" "
    for i in range(0,len(s)):
        ascii[ord(s[i])-97] -= +1
    for i in range(0,len(ascii)-1):
        if ascii[i] != 0:
            occ += chr(i+97) +str(ascii[i]) 
    return occ

s=input("enter the string:")
res=generateoccstr(s)
print(res)