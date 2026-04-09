#DUPLICATES-ele's that occur more than once
#NON-DUPLICATES:ele's that occur atleast once
#UNIQUE-ele's that occur exactly once
# arr={1,22,-3,1,-3,2,-3,1}
# dup=[1,-3]    # nondup=[1,22,-3,2]    # unique=[22,2]
# table elements              :1,22,-3,2
#occurance of each num        :3,1,3,1
#DICTIONARY:It is a data structure, it stores the value in key format, Each pair of key-value is called as an "item", "{}"-->Represents dictionary.
#KEY:The unique value present in a dictionary, key ele's cannot be duplicated,if tried to duplicate then the existing keys value will get replaced, mutable objects are not allowed to be a key.
#VALUE:It can be duplicated, multiple keys can have the same value, Any value can be passed as as value in dictionary.
# len(dict_name)-->It returns the whole num, It is used to count the num of items present in a given dictionary.
# When to use  dictionary?--> To maintain any occurance of an element, it helps to store info in "key-value" format

dict={101:"anjali",102:"Raghu",103:"sia",104:"Arbaaz"}
print(dict)
dict[103]="Ramu"
print(dict)

#WAP to seggregate between the duplicates,non duplicates and unique ele's present in a given array
def createintarr():
    print("Enter the vals into the array to be created:")
    arr=[]
    while True:
        try:
           n=int(input("Enter the number:"))
           arr.append(n)
        except Exception as e:
            return arr

def seggregation(arr):
    dict={}
    for i in range(0,len(arr)):
        if arr[i] in dict:
            dict[arr[i]]=dict[arr[i]]+1
        else:
            dict[arr[i]]=1
    dup,nondup,unique=[],[],[]
    for key,val in dict.items():
        if val > 1:
            dup.append(key)
        if val >= 1:
            nondup.append(key)
        if val==1:
            unique.append(key)
    return dup,nondup,unique
arr=createintarr()
print("original array:",arr)
resdup,resnondup,resunique=seggregation(arr)
print("Duplicates:",resdup)
print("Non-duplicates",resnondup)
print("Unique:",resunique)






