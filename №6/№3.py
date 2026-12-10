# Шахматная доска
col1 = int(input('Столбец первой клетки: '))
row1 = int(input('Строка первой клетки: '))
col2 = int(input('Столбец второй клетки: '))
row2 = int(input('Строка второй клетки: '))

if (col1 + row1) % 2 == (col2 + row2) % 2:
    print('YES')
else:
    print('NO')