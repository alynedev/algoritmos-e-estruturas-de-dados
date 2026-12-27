# Retorna o caminho mínimo em um grafo não ponderado
from collections import deque

def last_letter(name):
    return name[-1] == letter

def bfs(start):
    research_queue = deque()
    research_queue += graph[start]
    verified = set()
    while research_queue:
        person = research_queue.popleft()
        if not person in verified:
            if last_letter(person):
                print(f"{person} é a pessoa mais próxima de {start} com um nome que termina com {letter}!")
                return True
            else:
                research_queue += graph[person]
                verified.add(person)
    return False

letter = "n"
graph = {
    "você": ["alice", "bonny", "claire"],
    "alice": ["mary"],
    "bonny": ["mary", "dylan"],
    "claire": ["john"],
    "mary": [],
    "dylan": [],
    "john": []
}

print(bfs("você"))
print("Big O: O(V + E)")