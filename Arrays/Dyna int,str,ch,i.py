#WAP to create a dynamic integer array
def createinarr():
    print(" enter the values into the array to be created")
    arr=[]
    while True:
        try:
            num=int(input("enter a num"))
            arr.append(num)
        except Exception as e:
            return arr
arr=createinarr()
print("created array",arr)
print("======================================")

#WAP to create a dynamic string array
def createstrarr():
    print(" enter the values into the array to be created")
    arr=[]
    while True:
        num=input("enter a str: ")
        if num == "":
            return arr
        arr.append(num)
arr=createstrarr()
print("created array",arr)
print("================================")

#WAP to create a dynamic character array
def createchrarr():
    print(" enter the values into the array to be created")
    arr=[]
    while True:
        n=input("enter a char: ")
        if n == "":
            return arr
        arr.append(n[0])
arr=createchrarr()
print("created array",arr)
print("================================")

num=input("enter the num: ")
print(type(num))
print(num)
print("=================")

#for empty string
try: 
    num=int(input("enter the num: "))
    print(type(num))
    print(num)
except Exception as e:
    print("invalid input")