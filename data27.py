list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

list1list2 = []

for item in list1:
    if item in list2:
        list1list2.append(item)

print("Common elements:", list1list2)
