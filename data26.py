nums = [10, 45, 23, 67, 34]
unique_nums = list(set(nums))
if len(unique_nums) < 2:
    print("Not enough elements to find second largest")
else:
    unique_nums.sort(reverse=True)
    print("Second largest number:", unique_nums[1])
