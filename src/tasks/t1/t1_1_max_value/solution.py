def max_value(nums):
    current = nums[0]
    for x in nums:
        if x > current:
            current = x
    return current
