#WAP to reverse the given string(without recursion)
def reverse(s):
    newstr=""
    for i in range(0,len(s)):
            newstr=s[i]+newstr
    return newstr
s=input("Enter the string:")
print("Original array:",s)
res=reverse(s)
print("The reversed string:",res)

#Using Recursion incrementing loop
def reverserecur(s,newstr,i):
      if i>=len(s):
            return newstr
      newstr=s[i]+newstr
      return reverserecur(s,newstr,(i+1))
s=input("Enter the string:")
print("Original array:",s)
res1=reverserecur(s,"",0)
print("Reversed string using incre recursion cycle:",res1)




