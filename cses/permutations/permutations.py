n = int(input())

result  = []

evens = []
odds = []

for i in range(1, n + 1):
    if i % 2 == 0:
        evens.append(i)
    else:
        odds.append(i)

if n == 2 or n == 3:
    print("NO SOLUTION")
else:
    result += evens
    result += odds
    for i in result:
        print(i, end=' ')