def average(numbers):
    if len(numbers) == 0:
        return 0  
    return sum(numbers) / len(numbers)

nums = [10, 20, 30, 40, 50]
print("Average:", average(nums))
