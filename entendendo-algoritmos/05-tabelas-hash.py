# Importante para evitar colisões:
# Fator de carga baixo (a partir de 0.7 fazer redimensionamento) 
# Boa função hash (como a funçâo SHA)
def hash_function(array, key, value):
    index = (len(key) - 1) % len(array)
    if array[index] is not None:
        print(f"Colisão no índice {index} ao inserir '{key}'")
    array[index] = value
    
batteries = [None]*4
hash_function(batteries, "A", 11)
hash_function(batteries, "AA", 22)
hash_function(batteries, "AAA", 33)
hash_function(batteries, "AAAA", 44)
hash_function(batteries, "AAAAA", 55)
print(batteries)