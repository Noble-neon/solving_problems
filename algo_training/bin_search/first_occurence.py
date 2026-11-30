items = [1, 2, 2, 2, 2, 5, 8]
target = 2

def binary_search_first_occurrence(items, target):
    low = 0
    high = len(items) - 1
    found_index = None

    while low <= high:
        mid = low + (high - low) // 2
        if items[mid] == target:
            found_index = mid
            high = mid - 1 # because the first occurrence will always be on the left side
        elif items[mid] > target:
            high = mid - 1
        else:
            low = mid + 1

    return -1 if found_index is None else found_index

print(binary_search_first_occurrence(items, target))