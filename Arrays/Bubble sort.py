#Bubble sort Ascending
def createintarr():
    print("Enter the ele's into the array")
    l1=[]
    while True:
        try:
            n=int(input("enter the num:"))
            l1.append(n)
        except Exception as e:
            return l1

def bubblesortasc(arr):
    n=len(arr)
    #cycles
    for i in range(0,(n-1)):
        #repeative comparision with neighbouring ele
        for j in range(0,(n-1-i)):
            if arr[j] > arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
arr=createintarr()
print("original array:",arr)
bubblesortasc(arr)
print("Bubble sort asc:",arr)

#Bubble sort descending
def bubblesortdesc(arr):
    n=len(arr)
    #cycles
    for i in range(0,(n-1)):
        #repeative comparision with neighbouring ele
        for j in range(0,(n-1-i)):
            if arr[j] < arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]
arr=createintarr()
print("original array:",arr)
bubblesortdesc(arr)
print("Bubble sort desc:",arr)





