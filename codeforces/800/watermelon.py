w = int(input())
flag = 'NO'
for i in range(4, w + 1, 2):
    if (w - i) % 2 == 0:
        flag = 'YES'
        break
print(flag)
