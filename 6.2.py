def floyd_algorithm_simple(W):
    n = len(W)
    D = [row[:] for row in W]

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if D[i][k] + D[k][j] < D[i][j]:
                    D[i][j] = D[i][k] + D[k][j]

    return D

# Матриця ваг
W = [
    [0, float('inf'), 6, 7, float('inf'), 1, float('inf'), float('inf')],
    [float('inf'), 0, 1, 3, float('inf'), 2, 4, float('inf')],
    [6, 1, 0, float('inf'), float('inf'), float('inf'), float('inf'), 7],
    [7, 3, float('inf'), 0, 9, float('inf'), float('inf'), float('inf')],
    [float('inf'), float('inf'), float('inf'), 9, 0, float('inf'), 5, float('inf')],
    [1, 2, float('inf'), float('inf'), float('inf'), 0, float('inf'), 3],
    [float('inf'), 4, float('inf'), float('inf'), 5, float('inf'), 0, 4],
    [float('inf'), float('inf'), 7, float('inf'), float('inf'), 3, 4, 0]
]

result = floyd_algorithm_simple(W)

print("Матриця відстаней за алгоритмом Флойда:")
for i, row in enumerate(result):
    print(f"{i+1}: {[int(x) if x != float('inf') else '∞' for x in row]}")

# Перевірка збігу
print("\nПеревірка збігу з ручними розрахунками:")
manual_result = [
    [0, 3, 4, 6, 12, 1, 7, 4],
    [3, 0, 1, 3, 9, 2, 4, 5],
    [4, 1, 0, 4, 10, 3, 5, 6],
    [6, 3, 4, 0, 9, 5, 7, 8],
    [12, 9, 10, 9, 0, 11, 5, 9],
    [1, 2, 3, 5, 11, 0, 6, 3],
    [7, 4, 5, 7, 5, 6, 0, 4],
    [4, 5, 6, 8, 9, 3, 4, 0]
]

all_match = True
print("Елемент | Авто | Вручну | Збіг")
print("-" * 30)
for i in range(len(result)):
    for j in range(len(result)):
        auto_val = int(result[i][j])
        manual_val = manual_result[i][j]
        match = "збігається" if auto_val == manual_val else "не збігається"
        if auto_val != manual_val:
            all_match = False
            print(f"D[{i+1},{j+1}] | {auto_val:4} | {manual_val:6} | {match}")

print(f"\nРезультат перевірки: {'ЗБІГАЮТЬСЯ' if all_match else 'НЕ ЗБІГАЮТЬСЯ'}")
