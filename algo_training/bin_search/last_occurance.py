items = [1, 2, 2, 2, 4, 4, 4, 7]
target = 2
# Expected:

def last_occurrence(items, target):
    low = 0
    high = len(items)
    occurrence = None

    while low <= high:
        mid = low + (high - low) // 2

        if items[mid] == target:
            occurrence = mid
            low = mid + 1
        elif items[mid] > target:
            high = mid - 1
        elif items[mid] < target:
            low = mid + 1
        print(items[low:high])

    return occurrence


print(last_occurrence(items, target))
