# map, zip, enumerate

def square(x):
    return x * x

nums = []
for i in range(1, 10):
    nums.append(i)

nums_s = list(map(square, nums))
nums_ziped = dict(zip(nums, nums_s))

nums_en = dict(enumerate(nums))

sums = []
for i, j in enumerate(nums_s):
    sums.append(i + j)

print(sums)




print(nums_s)
print(nums_ziped)
print(nums_en)