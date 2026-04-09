#WAP to rotate the given array towards LHS for "k" number of times
def createintarr():
    print("enter the values into the array")
    l1=[]
    while True:
        try:
            n = int(input("enter a num: "))
            l1.append(n)
        except Exception as e:
            return l1
        
def reversearr(arr,i,j):
    while i < j:
        arr[i],arr[j]=arr[j],arr[i]
        i +=1
        j -=1
#Left rotation
def leftrot(arr,k):
    n=len(arr)
    if k >=n:
        k=k%n
    #step1
    reversearr(arr,0,(k-1))
    #step2
    reversearr(arr,k,(n-1))
    #step3
    reversearr(arr,0,(n-1))
arr=createintarr()
k=int(input("Enter the no of rotations:"))
print("Original array:",arr)
leftrot(arr,k)
print("left rotation",arr)

#Towards RHS
def reversearr(arr,i,j):
    while i < j:
        arr[i],arr[j]=arr[j],arr[i]
        i +=1
        j -=1
#Right rotation
def rightrot(arr,k):
    n=len(arr)
    if k >=n:
        k=k%n
    #step1
    reversearr(arr,0,(n-1))
    #step2
    reversearr(arr,k,(n-1))
    #step3
    reversearr(arr,0,(k-1))
arr=createintarr()
k=int(input("Enter the no of rotations:"))
print("Original array:",arr)
rightrot(arr,k)
print("right rotation",arr)









