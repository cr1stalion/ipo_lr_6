import random


rows = random.randint(4, 8)
cols = random.randint(4, 8)


values = [-3, -5, -2, -12, 0, 15, 4, 7, 2]


matrix = []
for i in range(rows):
    row = []
    for j in range(cols):
        row.append(random.choice(values))
    matrix.append(row)


print("Сгенерированная матрица:")
for i in range(rows):
    for j in range(cols):
        print(f"{matrix[i][j]:4}", end="")
    print()


even_sum = 0
for i in range(rows):
    for j in range(cols):
        if matrix[i][j] % 2 == 0:
            even_sum += matrix[i][j]

print(f"\nСумма всех четных элементов: {even_sum}")