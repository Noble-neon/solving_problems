n = int(input())

result = 0
divisor = 5
while n >= divisor:
    result += n // divisor
    divisor *= 5
print(result)