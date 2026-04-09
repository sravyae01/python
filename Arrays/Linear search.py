#Linear search
def createarr():
    arr=[]
    print("Enter the vals into the array to be created:")
    while True:
        try:
            n=int(input("Enter num:"))
            arr.append(n)
        except Exception as e:
            return arr
def linearsearch(arr,target):
    for i in range(0,len(arr)):
        if arr[i]==target:
            return True,i
        return False,i
arr=createarr()
print(arr)
target=int(input("Enter the target element to be searched:"))
flag,index=False,-1
for i in range(0,len(arr)):
    if arr[i]==target:
        flag=True
        index=i
        break
if flag:
    print(f"The {target} ele found at index of{index}")
else:
    print(f"The {target} ele not found")
print("==================================")

