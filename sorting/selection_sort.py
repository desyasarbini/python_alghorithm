def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_num = i
        for j in range(i+1, n):
            if arr[j] > arr[min_num]:
                min_num = j
        arr[j], arr[min_num] = arr[min_num], arr[i]

my_list = [64, 34, 75, 12, 22, 11, 90]
selection_sort(my_list)
print("Selection Sorted Array:", my_list)