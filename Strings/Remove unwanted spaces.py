def strwordreversal(s):
    s=s+" " #for the last extra cycle(for the last word)
    nwrd,nsen="",""
    for i in range(0,len(s)):
        if s[i] !=" ":
            nwrd=s[i]+nwrd
        elif nwrd != "":
            if nsen == "":
                nsen=nsen+nwrd
            else:
                nsen=nsen + " "+nwrd
            nwrd=""
    return nsen
s=input("Enter the string:")
res=strwordreversal(s)
print("After removing spaces:",res)
