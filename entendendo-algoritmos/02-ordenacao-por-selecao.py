def selection_sort(array):
    for i in range(0, len(array) - 1):
        minor = i
        for j in range(i + 1, len(array)):
            if array[j] < array[minor]:
                minor = j
        array[i], array[minor] = array[minor], array[i]
    return array

numbers = [4, 32, 15, -7, 0, 51, 10]
print(selection_sort(numbers))
print("Big O: O(n^2)")