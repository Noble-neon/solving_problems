import sys

data = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
nums = data[1:]


c = 0
for i in range(n - 1):
    if nums[i] > nums[i + 1]:
        increase = nums[i] - nums[i + 1]
        c += increase
        nums[i + 1] += increase
print(c)