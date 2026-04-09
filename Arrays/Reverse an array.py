#WAP to reverse an array without taking third memory
def createintarr():
    print("enter the values into the array")
    l1=[]
    while True:
        try:
            n = int(input("enter a num: "))
            l1.append(n)
        except Exception as e:
            return l1

def reversearray():
    i,j=0,len(arr)-1
    while i < j:
        arr[i],arr[j]=arr[j],arr[i]
        i +=1
        j -=1
arr=createintarr()
print("original array:",arr)
reversearray()
print("reversed array:",arr)