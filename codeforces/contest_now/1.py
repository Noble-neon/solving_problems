t = int(input())
for i in range(t):
    l, a, b = map(int, input().split())
    straw = [0] * l
    blueb = [0] * l
    s = 0

    indx_straw = 0
    indx_blub = 0

    n = 0
    while straw[indx_straw] != 1:
        straw[indx_straw] = 1
        n += 1
        indx_straw = n * a % l
    n = 0

    while blueb[indx_blub] != 1:
        blueb[indx_blub] += 1
        n += 1
        indx_blub = n * b % l

    for j in range(l):
        if straw[j] and blueb[j]:
            s+=1
    print(s)

