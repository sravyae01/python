#WAP to merge the given 2 integer arrays one after the other
def createintarr():
    print("Enter the ele into the array to be created:")
    array=[]
    while True:
        try:
            n=int(input("Enter the num:"))
            array.append(n)
        except Exception as e:
            return array
print("Enter the ele's into the first array:")
arr1=createintarr()
print("Enter the ele's into the second array:")
arr2=createintarr()
print("Array1:",arr1)
print("Array2:",arr2)
res=arr1+arr2
print("The concatenated array",res)

#Extend
print("Enter the ele's into the first array:")
arr1=createintarr()
print("Enter the ele's into the second array:")
arr2=createintarr()
print("Array1:",arr1)
print("Array2:",arr2)
arr1.extend(arr2)
print("The concatenated array")

#Append
print("Enter the ele's into the first array:")
arr1=createintarr()
print("Enter the ele's into the second array:")
arr2=createintarr()
for i in range(0,len(arr2)):
    arr1.append(arr2[i])
print("Array1:",arr1)
print("Array2:",arr2)

#Insert
print("Enter the ele's into the first array:")
arr1=createintarr()
print("Enter the ele's into the second array:")
arr2=createintarr()
for i in range(0,len(arr2)):
    arr1.insert(len(arr1),arr2[i])
print("Array1:",arr1)
print("Array2:",arr2)












