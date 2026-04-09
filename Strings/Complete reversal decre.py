#without recursion
def stringreversal(s):
      newstr=""
      for i in range(len(s)-1,0-1,-1):
            newstr=newstr+s[i]
      return newstr
s=input("Enter the string:")
res=stringreversal(s)
print("enter the reversal string:",res)

#with recursion decrementing
def reverserecur1(s,newstr,i):
      if i < 0:
            return newstr
      newstr=newstr+s[i]
      return reverserecur1(s,newstr,(i-1))
s=input("Enter the string:")
res1=reverserecur1(s,"",len(s)-1)
print("Reversed string using decre recursion cycle:",res1)
