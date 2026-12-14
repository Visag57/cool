m = int(input("Количество организмов: "))
p = int(input("Увеличение в процентах: "))
n = int(input("Количество дней: "))

for day in range(1, n + 1):
    print(day, m)
    m = m + m * (p/100)