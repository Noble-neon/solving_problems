t = int(input())

for _ in range(t):
    x, k = map(int, input().split())

    if k == 1:
        if 1 <= x <= 3:
            print("YES")
        else:
            print("NO")
        continue

    odd = (k + 1) // 2
    even = k // 2

    min_sum = odd * 1 + even * 2
    max_sum = odd * 3 + even * 2

    if min_sum <= x <= max_sum:
        print("YES")
    else:
        print("NO")