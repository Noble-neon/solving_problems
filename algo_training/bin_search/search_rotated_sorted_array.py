items = [40, 50, 60, 70, 10, 20, 30]
target = 20
# Expected: 5

def search_rotated_array(items, target):
    high = len(items) - 1
    low = 0

    while low <= high:
        mid = low + (high - low) // 2

        if items[mid] == target:
            return mid

        # then left half is sorted
        if items[low] <= items[mid]:
            if items[low] <= target < items[mid]:
                high = mid - 1
            else:
                low = mid + 1

        # then right half is sorted
        else:
            if items[mid] < target <= items[high]:
                low = mid + 1
            else:
                high = mid - 1

    return None
print(search_rotated_array(items, target))
