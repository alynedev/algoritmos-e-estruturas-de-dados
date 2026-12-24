def binary_search(array, item):
    low = 0
    high = len(array) - 1
    while low <= high:
        mid = (low + high) // 2
        guess = array[mid]
        if guess == item:
            return mid
        if guess < item:
            low = mid + 1
        else:
            high = mid - 1
    return None

odd_numbers = [1, 3, 5, 7, 9]
print(binary_search(odd_numbers, 9))
print(binary_search(odd_numbers, -1))
print("Big O: O(log n)")