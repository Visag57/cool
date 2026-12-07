"""Программа для расчета подоходного налога и суммы дохода после вычета."""
TAX_RATE = 0.13

income = float(input("Введите годовой доход:" ))
tax = income * TAX_RATE
total = income - tax
print(f"Общая сумма дохода: {income:.2f}")
print(f"Сумма рассчитаного налога: {tax:.2f}")
print(f"Сумма 'на руки' после вычета налога: {total:.2f}")
