def createintarr():
    print("Enter the ele into the array to be created:")
    array=[]
    while True:
        try:
            n=int(input("Enter the num:"))
            array.append(n)
        except Exception as e:
            return array
        
def mergesortmerging(arr,start,mid,end):
    res=[]
    i,j=start,mid+1
    for k in range(0,(mid+end)+1):
        if i <= mid and j <= end:
            if arr[i] < arr[j]:
                res.append(arr[i])
                i +=1
            else:
                res.append(arr[j])
                j +=1
        else:
            if i <= mid:
                res.append(arr[i])
                i +=1
            elif j <= end:
                res.append(arr[j])
                j +=1
    #3. To update the res[] into arr[]
    for k in range(0,len(res)):
        arr[start]=res[k]
        start +=1

def mergesortdiv(arr,start,end):
    if start >= end:
        return
    mid=(start+end)//2
    #LHS
    mergesortdiv(arr,start,(mid))
    #RHS
    mergesortdiv(arr,(mid+1),end)
    #2 start merging
    mergesortmerging(arr,start,mid,end)
print("Enter the ele's into array:")
arr=createintarr()
print("Original array:",arr)
mergesortdiv(arr,0,len(arr)-1)
print("sorted arr:",arr)
