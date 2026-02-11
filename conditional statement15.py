a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b:
    if a >= c:
        print("Largest num:", a)
    else:
        print("Largest num:", c)
else:
    if b >= c:
        print("Largest num:", b)
    else:
        print("Largest num:", c)
