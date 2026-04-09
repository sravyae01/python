def fibbnum(pos):
    if pos==0 or pos==1:
        return pos
    return fibbnum(pos-1)+fibbnum(pos-2)

pos=int(input("Enter the number:"))
res=fibbnum(pos)
print(f"The fibbonacci num present at position:{pos} is: {res}")
