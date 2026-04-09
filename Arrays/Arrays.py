l1=[10,20,30]
print(type(l1))
print(len(l1))
print("===========================================")

dict={101:"A",102:"B"}
print(type(dict))
print(len(dict))
print("========================")

s1="abbcd"
print(type(s1))
print(len(s1))
print("==================================")

t1=(101,102,101,103)
print(type(t1))
print(len(t1))
print("==============================")

set1={101,102,103,104}
print(type(set1))
print(len(set1))
print("=============================")

#Append
l1=[]
print(len(l1))
#print(l1[0])
#l1[0]=100
l1.append(10)
l1.append(-5)
l1.append([23,33,43])
l2=[100,200,300]
print(l2)
l1.append(l2)
print(l1)
l2[0]=50
l1[3][1]=25
print(l2)
print(l1)
print("=======================")

#Insert and Extend
l3=[1,2,3]
print(l3)
l3[1]=200
print(l3)
l3.insert(1,111)
l3.insert(0,25)
l3.insert(255,300)
l3.insert(4,"abc")
print(l3)
l4=[2,4]
print(l4)
print(l3)
l3.extend(l4)
l4[0]=33
l3[8]=12
print(l4)
print(l3)

num=input("Enter the num:")
print(type(num))
print(num)

num=int(input("Enter the num:"))
print(type(num))
print(num)