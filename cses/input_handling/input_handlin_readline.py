# 1
import sys

n = int(sys.stdin.readline())
for _ in range(n):
    a, b = map(int, sys.stdin.readline().split())
    print(a + b)
# 2
import sys

data = list(map(int, sys.stdin.buffer.read().split()))

n = data[0]
nums = data[1:]
print(max(nums))
print(min(nums))
print(sum(nums))
# 3
import sys

data = list(map(int, sys.stdin.buffer.read().split()))
a = data[0]
n = 2
sums_three = []
for _ in range(a):
    number_cases = data[n]
    s = 0
    for i in data[n: number_cases + n]:
        s += i
    print(s)
    n = number_cases + n + 1

b = list(map(int, sys.buffer.read().split()))
