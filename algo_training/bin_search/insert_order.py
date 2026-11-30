items = [2, 3, 5, 7, 9]
target = 12

def insert_to_preserve_order(items, target):
    low = 0
    high = len(items)
    while low < high:
        mid = low + (high - low) // 2
        if items[mid] >= target:
            high = mid
        elif items[mid] < target:
            low = mid + 1

    return low
print(insert_to_preserve_order(items, target))