def mis_num(n, nums):
    nums = sorted(nums)

    for i in range(0, len(nums) - 1):
        if nums[i] + 1 != nums[i+1]:
            return nums[i] + 1

    if nums[0] != 1:
        return 1
    elif nums[-1] != n:
        return n
    return 'not found'

def handle_input():
    res = []
    m = input()
    m = m.split()
    for i in m:
        res.append(int(i))
    return res

def mis_num_n(n, nums):
    s_expected = n * (n + 1) // 2
    s = 0
    for i in nums:
        s += i
    return  s_expected - s

print(mis_num_n(int(input()), handle_input()))