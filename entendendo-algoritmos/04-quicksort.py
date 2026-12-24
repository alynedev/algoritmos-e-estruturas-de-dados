def quicksort(array):
    if len(array) < 2:
        return array
    else:
        mid = len(array) // 2
        pivot = array[mid]
        rest = array[:mid] + array[mid + 1:]
        left = [i for i in rest if i <= pivot]
        right = [i for i in rest if i > pivot]
        return quicksort(left) + [pivot] + quicksort(right)

numbers = [4, 32, 15, -7, 0, 51, 10]
print(quicksort(numbers))
print("Big O: O(n log n) caso médio | O(n^2) pior caso")