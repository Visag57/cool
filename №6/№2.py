# Цвета колеса рулетки
number = int(input("Введите число: "))

if number < 0 or number > 36:
    print('Ошибка ввода')
elif number == 0:
    print('Зелёный')
elif 1 <= number <= 10:
    if number % 2 == 0:
        print('Чёрный')
    else:
        print('Красный')
elif 11 <= number <= 18:
    if number % 2 == 0:
        print('Чёрный')
    else:
        print('Красный')
elif 19 <= number <= 28:
    if number % 2 == 0:
        print('Чёрный')
    else:
        print('Красный')
else:
    if number % 2 == 0:
        print('Красный')
    else:
        print('Чёрный')