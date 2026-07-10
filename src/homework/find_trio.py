def find_trio(nums, target):
    for i in range(len(nums)):
        for j in range(i+1, len(nums)):
            for k in range(j+1, len(nums)):

                if nums[i]+nums[j]+nums[k]==target:
                    return (nums[i], nums[j], nums[k])
                
    return None

print(find_trio([2, 7, 4, 1, 5, 6, 9, 3], 12))