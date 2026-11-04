import sys

data  = list(map(int, sys.stdin.buffer.read().split()))
n = data[0]
coordinates = data[1:]

for i in range(0, len(coordinates), 2):
    y, x = coordinates[i], coordinates[i + 1]

    square = max(x, y)

    if square % 2 == 0:
        if x > y:
            print((square - 1) ** 2 + y)
        else:
            print(square ** 2 - x + 1)
    else:
        if y > x:
            print((square - 1) ** 2 + x)
        else:
            print(square**2- y + 1)


