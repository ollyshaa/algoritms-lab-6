import heapq

def dijkstra(adj_list, weights, s):
    n = len(adj_list)
    pred = [-1] * n
    dist = [float('inf')] * n

    dist[s] = 0
    pq = [(0, s)]

    while pq:
        current_dist, u = heapq.heappop(pq)

        if current_dist > dist[u]:
            continue

        for v in adj_list[u]:
            weight = weights[(u, v)]
            new_dist = dist[u] + weight

            if new_dist < dist[v]:
                dist[v] = new_dist
                pred[v] = u
                heapq.heappush(pq, (new_dist, v))

    return pred, dist

adj_list = {
    0: [2, 3, 5],
    1: [2, 3, 5, 6],
    2: [0, 1, 7],
    3: [0, 1, 4],
    4: [3, 6],
    5: [0, 1, 7],
    6: [1, 4, 7],
    7: [2, 5, 6]
}

weights = {
    (0, 2): 6, (2, 0): 6,  # 1-3
    (0, 3): 7, (3, 0): 7,  # 1-4
    (0, 5): 1, (5, 0): 1,  # 1-6
    (1, 2): 1, (2, 1): 1,  # 2-3
    (1, 3): 3, (3, 1): 3,  # 2-4
    (1, 5): 2, (5, 1): 2,  # 2-6
    (1, 6): 4, (6, 1): 4,  # 2-7
    (2, 7): 7, (7, 2): 7,  # 3-8
    (3, 4): 9, (4, 3): 9,  # 4-5
    (4, 6): 5, (6, 4): 5,  # 5-7
    (5, 7): 3, (7, 5): 3,  # 6-8
    (6, 7): 4, (7, 6): 4   # 7-8
}

# Запуск алгоритму з вершини 1 (індекс 0)
start_vertex = 0
pred, dist = dijkstra(adj_list, weights, start_vertex)

# Вивід результатів
print("Результати алгоритму Дейкстри:")
print("Вершина | Відстань | Попередник")
print("-" * 30)
for i in range(len(dist)):
    print(f"{i+1:7} | {dist[i]:8} | {pred[i]+1 if pred[i] != -1 else 'None'}")

# Перевірка збігу з ручними розрахунками
print("\nПеревірка збігу з ручними розрахунками:")
manual_dist = [0, 3, 4, 6, 12, 1, 7, 4]
manual_pred = [-1, 5, 1, 1, 6, 0, 1, 5]

print("Вершина | Авто (dist) | Вручну (dist) | Збіг")
print("-" * 45)
all_match = True
for i in range(len(dist)):
    match = "збігається" if dist[i] == manual_dist[i] else "не збігається"
    if dist[i] != manual_dist[i]:
        all_match = False
    print(f"{i+1:7} | {dist[i]:11} | {manual_dist[i]:13} | {match}")

print(f"\nРезультат перевірки: {'ЗБІГАЮТЬСЯ ' if all_match else 'НЕ ЗБІГАЮТЬСЯ'}")