def sum_prefix(nums, n):
    total = 0
    for i in range(n):
        total += nums[i]
    return total
