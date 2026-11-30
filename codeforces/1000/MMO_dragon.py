s, n = map(int, input().split())
x_y = []
for i in range(n):
    x, y = map(int, input().split())
    x_y.append((x, y))

x_y.sort()
flag = 'YES'
for j in x_y:
    x = j[0]
    y = j[1]
    if x >= s:
        flag = 'NO'
        break
    else:
        s+= y
print(flag)

