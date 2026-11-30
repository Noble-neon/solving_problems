t = int(input())
for _ in range(t):
    n = int(input())
    s = input()

    c = 0
    min_c = 0

    for ch in s:
        if ch in '(':
            c += 1
        else:
            c -= 1

        if c < min_c:
            min_c = c

    print(-min_c)