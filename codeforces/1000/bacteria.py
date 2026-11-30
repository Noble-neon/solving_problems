x = int(input())
ans = 0

while x > 0:
    divisor = 2
    while x // divisor > 1:
        divisor *= 2

    x -= divisor
    ans += 1

print(ans)