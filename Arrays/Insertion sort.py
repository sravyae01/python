#Ascending order
def createintarr():
    print("Enter the ele's into the array")
    l1=[]
    while True:
        try:
            n=int(input("enter the num:"))
            l1.append(n)
        except Exception as e:
            return l1
        
def insertionsortasc(arr):
    n=len(arr)
    #cycles
    for i in range(0,(n-1)):
        #repeative comparision with neighbouring ele
        for j in range(i+1,0,-1):
            if arr[j-1] > arr[j]:
                arr[j-1],arr[j]=arr[j],arr[j-1]
arr=createintarr()
print("original array:",arr)
insertionsortasc(arr)
print("insertion sort asc:",arr)

#Descending order
def insertionsortdesc(arr):
    n=len(arr)
    #cycles
    for i in range(0,(n-1)):
        #repeative comparision with neighbouring ele
        for j in range(i+1,0,-1):
            if arr[j-1] < arr[j]:
                arr[j-1],arr[j]=arr[j],arr[j-1]
arr=createintarr()
print("original array:",arr)
insertionsortdesc(arr)
print("insertion sort desc:",arr)
