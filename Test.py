def magic(arr, size, target):
    if size == 0 :
        return 0
    if arr[size - 1] == target:
        return 1 + magic(arr, size - 1, target)
    return magic(arr, size - 1, target)

arr = [3, 4, 1, 4, 5, 12, 4]
target = 4
print(magic(arr, len(arr), target))