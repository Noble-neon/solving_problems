import sys

data = list(map(int, sys.stdin.buffer.read().split()))
a = data[0]
n = 1
sums_three = []
for _ in range(a):
    number_cases = data[n]
    s = 0
    for i in data[n + 1: number_cases + n + 1]:
        s += i
    sys.stdout.write(s)
    n = number_cases + n + 1