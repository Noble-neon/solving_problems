t = int(input())

for q in range(t):
    n = int(input())
    s = input()

    possible = False

    for i in range(n - 1):
        if s[i] == s[i + 1]:
            possible = True
            break

    if n % 2 == 0 and possible:
        print("YES")
    else:
        print("NO")
