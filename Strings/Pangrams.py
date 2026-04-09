def strpangramfilter(s):
    nstr=""
    for i in range(0,len(s)):
        if "A" <= s[i] <= "Z":
            nstr=nstr+chr(ord(s[i])+32)
        elif "a" <= s[i] <= "z":
            nstr=nstr+s[i]
    return nstr

def ispangram(s):
    s=strpangramfilter(s)
    if len(s)<26:
        return False
    
    dict={}
    for i in range(0,len(s)):
        if s[i] in dict:
            dict[s[i]] = dict[s[i]]+1
        else:
            dict[s[i]]=1
    #print(dict)
    return len(dict)==26

s=input("Enter the string:")
flag=ispangram(s)
if flag:
    print("pangram")
else:
    print("not pangram")




