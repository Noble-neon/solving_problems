n, k_indx = map(int, input().split())
a = list(map(int, input().split()))
c = 0
k = a[k_indx - 1]

for i in a:
    if i >= k and i > 0:
        c+=1

print(c)