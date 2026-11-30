import sys
n = int(input())
ctr = 0
for i in range(n):
    a, b, c = map(int, sys.stdin.readline().split())
    if (a + b + c) > 1:
        ctr += 1
print(ctr)