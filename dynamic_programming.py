# 01. Задача о рюкзаке (0-1 Knapsack) с помощью динамического программирования
def knapsack(capacity: int, weights: list[int], values: list[int]) -> int:
    n = len(weights)
    # dp[i][w] — максимальная стоимость, которую можно набрать из первых i предметов при вместимости w
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(
                    values[i - 1] + dp[i - 1][w - weights[i - 1]],  # берём предмет
                    dp[i - 1][w]                                    # не берём предмет
                )
            else:
                dp[i][w] = dp[i - 1][w]

    return dp[n][capacity]


# 02. Длина наибольшей общей подпоследовательности (LCS) двух строк
def lcs_length(str1: str, str2: str) -> int:
    m, n = len(str1), len(str2)
    # dp[i][j] — длина LCS для префиксов str1[:i] и str2[:j]
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if str1[i - 1] == str2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[m][n]


# 03. Количество способов разбить число n на сумму натуральных чисел (разбиения числа)
def count_partitions(n: int) -> int:
    if n < 0:
        return 0
    # dp[i] — количество способов представить число i в виде суммы положительных слагаемых
    dp = [0] * (n + 1)
    dp[0] = 1  # один способ разбить 0 (пустая сумма)

    for num in range(1, n + 1):
        for i in range(num, n + 1):
            dp[i] += dp[i - num]

    return dp[n]


# 04. Алгоритм Флойда-Уоршелла для поиска кратчайших путей между всеми парами вершин
def floyd_warshall(graph_matrix: list[list[float]]) -> list[list[float]]:
    n = len(graph_matrix)
    # Создаём копию матрицы расстояний, чтобы не изменять исходную
    dist = [row[:] for row in graph_matrix]

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist


if __name__ == "__main__":
    print("=== 01. Задача о рюкзаке (0-1 Knapsack) ===")
    item_weights = [2, 3, 4, 5]
    item_values = [3, 4, 5, 6]
    max_capacity = 5
    print(f"Веса: {item_weights}, Стоимости: {item_values}, Вместимость: {max_capacity}")
    print("Максимальная стоимость:", knapsack(max_capacity, item_weights, item_values), "\n")

    print("=== 02. Наибольшая общая подпоследовательность (LCS) ===")
    s1, s2 = "AGGTAB", "GXTXAYB"
    print(f"Строки: '{s1}' и '{s2}'")
    print("Длина LCS:", lcs_length(s1, s2), "\n")  # общая подпоследовательность: "GTAB" (длина 4)

    print("=== 03. Количество разбиений числа n на сумму ===")
    number = 5
    # Для 5 существует 7 разбиений: 5, 4+1, 3+2, 3+1+1, 2+2+1, 2+1+1+1, 1+1+1+1+1
    print(f"Количество способов разбить число {number}:", count_partitions(number), "\n")

    print("=== 04. Алгоритм Флойда-Уоршелла ===")
    INF = float("inf")
    adj_matrix = [
        [0,   3,   INF, 7],
        [8,   0,   2,   INF],
        [5,   INF, 0,   1],
        [2,   INF, INF, 0]
    ]
    shortest_paths = floyd_warshall(adj_matrix)
    print("Матрица кратчайших расстояний между всеми парами вершин:")
    for row in shortest_paths:
        print(" ", [x if x != INF else "∞" for x in row])
