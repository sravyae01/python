#Ascending order
def createintarr():
    print("enter the values into the array")
    l1=[]
    while True:
        try:
            n = int(input("enter a num: "))
            l1.append(n)
        except Exception as e:
            return l1

def binarysearchasc(arr,target):
    start, end=0,len(arr)-1
    while start<=end:
        mid=(start+end)//2
        if target==arr[mid]:
            return mid
        
        #probability logic
        if target<arr[mid]:
            end=mid-1
        else:
            start=mid+1
    return -1

print("enter the elements in asc sorted array:")
arr=createintarr()
target=int(input("enter the num to be searched "))
print("original array:",arr)
res=binarysearchasc(arr,target)
if res==-1:
    print(f"{target} element is not present in the array")
else:
    print(f"{target} element is present in the array at index: {res}")

#Descending order
def binarysearchdesc(arr,target):
    start, end=0,len(arr)-1
    while start<=end:
        mid=(start+end)//2
        if target==arr[mid]:
            return mid
        
        #probability logic
        if target<arr[mid]:
            start=mid+1
        else:
            end=mid-1
    return -1

print("enter the elements in asc sorted array:")
arr=createintarr()
target=int(input("enter the num to be searched "))
print("original array:",arr)
res=binarysearchdesc(arr,target)
if res==-1:
    print(f"{target} element is not present in the array")
else:
    print(f"{target} element is present in the array at index: {res}")

#Order agnostic binary search
def orderagnosticbinarysearch(arr,target):
    start, end=0,len(arr)-1

    flag="asc"
    if arr[start]>arr[end]:
        flag="desc"

    while start<=end:
        mid=(start+end)//2
        if target==arr[mid]:
            return mid
        
        if flag=="asc":
          #probability logic
            if target<arr[mid]:
                end=mid-1
            else:
                start=mid+1
        else:
            #probability logic
            if target<arr[mid]:
                start=mid+1
            else:
                end=mid-1
    return -1

print("enter the elements in asc sorted array:")
arr=createintarr()
target=int(input("enter the num to be searched "))
print("original array:",arr)
res=orderagnosticbinarysearch(arr,target)
if res==-1:
    print(f"{target} element is not present in the array")
else:
    print(f"{target} element is present in the array at index: {res}")
