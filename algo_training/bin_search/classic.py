items = [2, 5, 8, 12, 16, 23, 38]
target =  38

def binary_search(items, target):
    high = len(items) - 1
    low = 0
    steps = 0

    while low <= high:
        steps +=1
        mid = low + (high - low) // 2
        if items[mid] == target:
            print('found at index:', mid, steps)
            return mid
        elif items[mid] > target:
            high = mid - 1
        else:
            low = mid + 1

    print('not found')
    return -1

binary_search(items, target)
