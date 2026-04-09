def stranagramfilter(s):
    nstr=""
    for i in range(0,len(s)):
        if "A" <= s[i] <= "Z":
            nstr +=chr(ord(s[i])+32)
        elif "a" <= s[i] <= "z":
            nstr +=s[i]
    return nstr

def isanagram(s1,s2):
    s1=stranagramfilter(s1)
    s2=stranagramfilter(s2)
    if len(s1) !=len(s2):
        return False
    
    dict={}
    for i in range(0,len(s2)):
        #first string
        if s1[i] in dict:
            dict[s1[i]] = dict[s1[i]]+1
        else:
            dict[s1[i]]=+1
        
        #second string
        if s2[i] in dict:
            dict[s2[i]]=dict[s2[i]]-1
        else:
            dict[s2[i]]=-1
            
    for key,val in dict.items():
        if val !=0:
            return False
    return True
s1=input("Enter first string:")
s2=input("Enter second string:")
flag=isanagram(s1,s2)
if flag:
    print("Anagram")
else:
    print("not anagram")


