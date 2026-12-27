# Divide o problema em problemas menores até achar a solução
def substring(word_a, word_b):
    grid = [[0] * (len(word_b) + 1) for _ in range(len(word_a) + 1)]
    best = 0
    for i in range(1, len(word_a) + 1):
        for j in range(1, len(word_b) + 1):
            if word_a[i - 1] == word_b[j - 1]:
                grid[i][j] = grid[i - 1][j - 1] + 1
                if grid[i][j] > best:
                    best = grid[i][j]
            else:
                grid[i][j] = 0
    return best, grid

def subsequence(word_a, word_b):
    grid = [[0] * (len(word_b) + 1) for _ in range(len(word_a) + 1)]
    for i in range(1, len(word_a) + 1):
        for j in range(1, len(word_b) + 1):
            if word_a[i - 1] == word_b[j - 1]:
                grid[i][j] = grid[i - 1][j - 1] + 1
            else:
                grid[i][j] = max(grid[i - 1][j], grid[i][j - 1])
    return grid[-1][-1], grid

best, grid = substring("fosh", "fish")
for row in grid[1:]:
    print(row[1:])
print("Maior substring:", best)

best, grid = subsequence("fosh", "fish")
for row in grid[1:]:
    print(row[1:])
print("Maior subsequência:", best)