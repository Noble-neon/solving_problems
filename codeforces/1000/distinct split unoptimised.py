import sys
t= int(input())

for _ in range(t):
    n = int(sys.stdin.readline())
    s = sys.stdin.readline().strip()


    arr = []
    for j in range(n - 1):
        a = set(s[:j + 1])
        b = set(s[ j + 1: ])
        arr.append(len(a) + len(b))
    print(max(arr))