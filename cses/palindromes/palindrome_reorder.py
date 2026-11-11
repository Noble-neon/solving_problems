data = input()
def solve(data):
    length = len(data)
    frequency = [0] * 26

    for i in data:
        index = ord(i) - ord('A')
        frequency[index] += 1

    odd_n = 0
    for i in frequency:
        if not i % 2 == 0:
            odd_n += 1

    if length % 2 == 1 and odd_n == 1:
        pass
    elif length % 2 == 0 and odd_n == 0:
        pass
    else:
        return 'NO SOLUTION'

    first_part = ''
    middle = ''
    for i in range(26):
        if frequency[i] > 0:
            if frequency[i] % 2 == 0:
                first_part += chr(i + ord('A')) *  (frequency[i] // 2)
            else:
                first_part += chr(i + ord('A')) * (frequency[i] // 2)
                middle += chr(i + ord('A'))

    return  first_part + middle + first_part[::-1]

print(solve(data))