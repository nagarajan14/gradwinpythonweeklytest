a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

if b == 0:
    print("Division by zero is not allowed")
elif a % b == 0:
    print(a, "is divisible by", b)
else:
    print(a, "is not divisible by", b)
