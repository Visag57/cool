# Ход Ферзя
col1 = int(input('Столбец первой клетки: '))
row1 = int(input('Строка первой клетки: '))
col2 = int(input('Столбец второй клетки: '))
row2 = int(input('Строка второй клетки: '))

same_col = col1 == col2
same_row = row1 == row2
diagonal = abs(col1 - col2) == abs(row1 - row2)

if same_col or same_row or diagonal:
    print('Yes')
else:
    print('No')