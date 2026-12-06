a, b = map(int, input().split())

c = 0
c += a
while a // b > 0:
    x = a // b
    a = x + (a % b)
    c += x
print(c)