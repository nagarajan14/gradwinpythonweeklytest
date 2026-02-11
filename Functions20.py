def find(numbers):
    if not numbers:
        return None, None   
    return max(numbers), min(numbers)


nums = [10, 3, 45, 7, 22]
mx, mn = find(nums)

print("Maximum:", mx)
print("Minimum:", mn)
