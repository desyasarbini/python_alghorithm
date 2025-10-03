def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


my_list = [4, 2, 7, 1, 9, 5]
target = 7

result = linear_search(my_list, target)
if result != 1:
    print("Target value {target} found at index {result}")
else:
    print("Target value{target} not found")