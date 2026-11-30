n, m = map(int, input().split())
data = list(map(int, input().split()))

c = 1
time = 0

for i in range(0, m):
    target = int(data[i])
    if target >= c:
        time += target - c
    else:
        time += n - c + target
    c = target

print(time)



