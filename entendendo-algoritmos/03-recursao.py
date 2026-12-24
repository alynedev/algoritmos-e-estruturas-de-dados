# Sempre dividir em caso base e caso recursivo
def factorial(num):
    if num <= 1:
        return 1
    return num * factorial(num - 1)

print(factorial(3))

def recursive_sum(array):
    if len(array) == 0:
        return 0
    return array[0] + recursive_sum(array[1:])

print(recursive_sum([2, 6, 3, 9, 1]))

def count(array):
    if len(array) == 0:
        return 0
    return 1 + count(array[1:])

print(count([2, 6, 3, 9, 1]))