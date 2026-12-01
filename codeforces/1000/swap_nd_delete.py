t = int(input())
for _ in range(t):
    s = input().strip()
    n = len(s)
    total0 = s.count("0")
    total1 = n - total0

    good_len = 0
    for ch in s:
        if ch == "0":
            if total1 > 0:
                total1 -= 1
                good_len += 1
            else:
                break
        else:
            if total0 > 0:
                total0 -= 1
                good_len += 1
            else:
                break

    print(n - good_len)