import sys

data = list(map(int, sys.stdin.buffer.read().split()))

n = data[0]
piles = data[1:]

for i in range(0, len(piles) - 1, 2):
    a, b = piles[i], piles[i+1]
    if (a + b) % 3 == 0 and (3 * abs(a - b) <= a + b):
        print('YES')
    else:
        print('NO')