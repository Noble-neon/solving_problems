n = 49

# find the largest x that x2 <= n
def integer_square(n):
    high = n // 2 + 1 # a little optimization
    low = 0
    x = high
    while low < high:
        mid = low + (high - low) // 2
        mid_s = mid ** 2
        if mid_s <= n:
            x = mid
            low = mid + 1
        elif mid_s > n:
            high = mid - 1
    return x

print(integer_square(n))

