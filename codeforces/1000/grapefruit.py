t = int(input())
for i in range(t):
    n, k, p = map(int, input().split())
    a = sorted(map(int, input().split()))
    joy = 0

    pref = [0] * (n + 1)
    for idx in range(n):
        pref[idx + 1] = pref[idx] + a[idx]


    start_chunk = 0
    end_chunk = k
    while n >= end_chunk:
        s = pref[end_chunk] - pref[start_chunk]

        if s < p:
            joy += p
            start_chunk = end_chunk
            end_chunk = k + start_chunk

        else:
            break
    joy += pref[n] - pref[start_chunk]
    print(joy)
