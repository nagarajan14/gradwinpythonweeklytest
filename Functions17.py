def rectangle_area(length, width):
    return length * width

l = float(input("Enter length: "))
w = float(input("Enter width: "))

area = rectangle_area(l, w)
print("Area of rectangle:", area)
