n = int(input())

x_s = 0
y_s = 0
z_s = 0

for i in range(n):
    x, y, z = map(int, input().split())
    x_s += x
    y_s += y
    z_s += z
if x_s == 0 and y_s == 0 and z_s == 0:
    print('YES')
else:
    print('NO')