BANKNOTES = [5000, 2000, 1000, 500, 200, 100]

amount = int(input("Введите сумму для снятия (кратное 100): "))

if amount <= 0 or amount % 100 != 0 :
    print("Некорректная сумма: ")
else:
    remaning = amount
    print(f"Выдаем  {amount}")
    