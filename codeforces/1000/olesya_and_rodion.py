n, t = map(int, input().split())

ans = -1
# lets try naive first
#print( 10 ** (n - 1))
#print(int('9' * n))
for  i in range( 10 ** (n - 1) , int('9' * n) + 1):
    if i % t == 0:
        ans = i
        break
print(ans)