month = int(input("Введите месяц:"))

if month == 2:
    print("В этом месяце столько дней:", 28)
elif month == 4 or month == 6 or month == 9 or month == 11:
    print("В этом месяце столько дней:", 30)
else:
    print("В этом месяце столько дней:", 31)
