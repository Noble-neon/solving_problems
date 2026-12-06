t = int(input())

for _ in range(t):
    n = int(input())
    s = input().strip()
    s = s[::-1]
    c = n
    i = 0

    while n > i + 1:
        item = s[i]
        #print('debug item', item)
        #print('debug i', i)
        i += 1

        while n > i and item != s[i]:
            #print(f'i: {i}, {item}')

            item = s[i]
            c -= 1
            i += 1

            if i > n:
                break

    print('c: ', c)



