#WAP to merge the given 2 interger arrays at alternate indexes
# 0<=len(arr1),len(arr2)<=(10)**5
def createintarr():
    print("Enter the ele into the array to be created:")
    array=[]
    while True:
        try:
            n=int(input("Enter the num:"))
            array.append(n)
        except Exception as e:
            return array
        
def mergealternateindex(arr1,arr2):
    res=[]
    n1,n2=len(arr1),len(arr2)
    i,j=0,0
    for k in range(0,(n1+n2)):
        if i< n1 and k%2==0:
            res.append(arr1[i])
            i +=1
        elif j < n2 and k % 2 !=0:
            res.append(arr2[j])
            j +=1
        else:#special case
            if i < n1:
                res.append(arr1[i])
                i +=1
            elif j < n2:
                res.append(arr2[j])
                j +=1
    return res
print("Enter the ele's into the first array:")
arr1=createintarr()
print("Enter the ele's into the second array:")
arr2=createintarr()
res=mergealternateindex(arr1,arr2)
print("Array1:",arr1)
print("Array2:",arr2)
print("merged array",res)

#WAP to merge the given two ascending sorted array in ascending order
def mergeasc(arr1,arr2):
    res=[]
    n1,n2=len(arr1),len(arr2)
    i,j=0,0
    for k in range(0,(n1+n2)):
        if i< n1 and j < n2:
            if arr1[i] < arr2[j]:
              res.append(arr1[i])
              i +=1
            else:
                res.append(arr2[j])
                j +=1
        else:
            if i < n1:
                res.append(arr1[i])
                i +=1
            elif j < n2:
                res.append(arr2[j])
                j +=1
    return res
print("Enter the ele's into the first array in ascending order:")
arr1=createintarr()
print("Enter the ele's into the second array ascending order:")
arr2=createintarr()
res=mergeasc(arr1,arr2)
print("Array1:",arr1)
print("Array2:",arr2)
print("merged array",res)

#WAP to merge the given two ascending sorted array in ascending order
#without  taking third memory
def mergedesctoasc(arr1,arr2):
    i=0
    j=0
    while j < len(arr2):
        if i < len(arr1) and arr1[i] < arr2[j]:
            i +=1
        else:
            arr1.insert(i,arr2[j])
            i +=1
            j +=1
print("Enter the ele's into the first array in desc order:")
arr1=createintarr()
print("Enter the ele's into the second array in desc order:")
arr2=createintarr()
mergedesctoasc(arr1,arr2)
print("Array1:",arr1)
print("Array2:",arr2)

#WAP to merge the given two descending sorted array in descending order
def mergedesc(arr1,arr2):
    res=[]
    n1,n2=len(arr1),len(arr2)
    i,j=0,0
    for k in range(0,(n1+n2)):
        if i < n1 and j < n2:
            if arr1[i] > arr2[j]:
              res.append(arr1[i])
              i +=1
            else:
                res.append(arr2[j])
                j +=1
        else:
            if i < n1:
                res.append(arr1[i])
                i +=1
            elif j < n2:
                res.append(arr2[j])
                j +=1
    return res
print("Enter the ele's into the first array in ascending order:")
arr1=createintarr()
print("Enter the ele's into the second array ascending order:")
arr2=createintarr()
res=mergedesc(arr1,arr2)
print("Array1:",arr1)
print("Array2:",arr2)
print("merged array",res)

#WAP to merge the given two descending sorted array in descending order
#without third memory
















