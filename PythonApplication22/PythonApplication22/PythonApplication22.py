import random

def generate_adjacency_matrix(n, density=0.4):
    matrix = [[0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1, n):
            if random.random() < density:
                matrix[i][j] = matrix[j][i] = 1
    return matrix

def adjacency_list(matrix):
    adj = {}
    n = len(matrix)
    for i in range(n):
        adj[i] = [j for j in range(n) if matrix[i][j] == 1]
    return adj

def dfs_matrix_recursive(matrix, v, visited, order):
    visited[v] = True
    order.append(v)
    for i in range(len(matrix)):
        if matrix[v][i] == 1 and not visited[i]:
            dfs_matrix_recursive(matrix, i, visited, order)

def dfs_list_iterative(adj, start):
    visited = [False] * len(adj)
    stack = [start]
    order = []
    while stack:
        v = stack.pop()
        if not visited[v]:
            visited[v] = True
            order.append(v)
            for neighbor in reversed(adj[v]):
                if not visited[neighbor]:
                    stack.append(neighbor)
    return order

def dfs_matrix_iterative(matrix, start):
    n = len(matrix)
    visited = [False]*n
    stack = [start]
    order = []
    while stack:
        v = stack.pop()
        if not visited[v]:
            visited[v] = True
            order.append(v)
            for i in range(n-1, -1, -1):
                if matrix[v][i] == 1 and not visited[i]:
                    stack.append(i)
    return order

def main():
    print(" ГЕНЕРАЦИЯ МАТРИЦЫ СМЕЖНОСТИ ")

    # Ввод количества вершин с проверкой
    while True:
        try:
            n = int(input("Введите количество вершин графа : "))
            if 1 <= n <= 100:
                break
            print("Ошибка: число вершин должно быть от 1 до 100!")
        except ValueError:
            print("Ошибка: введите целое число!")

    matrix = generate_adjacency_matrix(n)
    
    print("\nМатрица смежности:")
    print("   " + " ".join(map(str, range(n))))
    for i in range(n):
        print(f"{i}: " + " ".join(str(x) for x in matrix[i]))

    adj = adjacency_list(matrix)
    print("\nСписок смежности:")
    for v in adj:
        print(f"Вершина {v}: " + " ".join(map(str, adj[v])))

    # Ввод стартовой вершины с проверкой
    while True:
        try:
            start = int(input(f"\nВведите вершину начала обхода (0-{n-1}): "))
            if 0 <= start < n:
                break
            print(f"Ошибка: вершина должна быть от 0 до {n-1}!")
        except ValueError:
            print("Ошибка: введите целое число!")

    print("\n2. ОБХОД В ГЛУБИНУ (матрица, рекурсивный)")
    visited = [False]*n
    order = []
    dfs_matrix_recursive(matrix, start, visited, order)
    print(f"Порядок обхода из вершины {start}: " + " ".join(map(str, order)))
    if all(visited):
        print("Граф связный - посещены все вершины")
    else:
        print("Граф несвязный - не все вершины посещены")

    print("\n3. ОБХОД В ГЛУБИНУ (список смежности, нерекурсивный)")
    order2 = dfs_list_iterative(adj, start)
    print(f"Порядок обхода из вершины {start}: " + " ".join(map(str, order2)))

    print("\n4. ОБХОД В ГЛУБИНУ (матрица, нерекурсивный)")
    order3 = dfs_matrix_iterative(matrix, start)
    print(f"Порядок обхода из вершины {start}: " + " ".join(map(str, order3)))

if __name__ == "__main__":
    main()

