items = [100, 85, 70, 55, 40, 25, 10]
target = 25

def binary_search_descending(items, target):
    high = len(items) - 1
    low = 0
    while low <= high:
        mid = low + (high - low) // 2
        if items[mid] == target:
            print('found', mid)
            return mid
        elif items[mid] > target:
            low = mid + 1
        else:
            print(items[low:high])
            high = mid - 1
    print('not found')
    return -1

binary_search_descending(items, target)