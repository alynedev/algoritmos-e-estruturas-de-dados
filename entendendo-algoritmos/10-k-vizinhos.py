# Usado em aprendizado de máquina, como em OCR por exemplo
import math

def distance(a, b):
    total = 0
    for i in range(len(a)):
        total += (a[i] - b[i]) ** 2
    return math.sqrt(total)

def knn(data, new_point, k):
    distances = []
    for features, label in data:
        distances.append((distance(features, new_point), label))
    distances.sort()
    neighbors = distances[:k]
    votes = {}
    for _, label in neighbors:
        votes[label] = votes.get(label, 0) + 1
    return max(votes, key=votes.get)

fruits = [
    ([2, 1], "laranja"),
    ([3, 2], "laranja"),
    ([4, 5], "laranja"),
    ([5, 6], "toranja"),
    ([6, 8], "toranja"),
    ([7, 9], "toranja"),
]

print(f"Classificação: {knn(fruits, [5, 5], 3)}")