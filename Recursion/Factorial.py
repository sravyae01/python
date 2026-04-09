def fact(n):
    if n <= 1:
        return 1
    return n * fact(n - 1)
n = int(input("enter a num:"))
res = fact(n)
print(f"the factorial of {n} is:{res}")