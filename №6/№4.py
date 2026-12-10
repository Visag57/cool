# Ход слона
col1 = int(input('Столбец первой клетки: '))
row1 = int(input('Строка первой клетки: '))
col2 = int(input('Столбец второй клетки: '))
row2 = int(input('Строка второй клетки: '))

if abs(col1 - col2) == abs(row1 - row2):
    print('Yes')
else:
    print('No')