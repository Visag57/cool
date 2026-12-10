temperature = float(input('Введите температуру (℃): '))
davlenie = int(input('Введите ваше давление: '))
pulse = int(input('Введите пульс (уд/мин): '))

# Значительное отклонение хотя бы одного параметра
if 35 > temperature > 38:
    print('Требуется врач')
elif 105 > davlenie > 140:
    print('Требуется врач')
elif 55 > pulse > 110:
    print('Требуется врач')
# Небольшое отклонение хотя бы одного параметра
elif  35 <= temperature <= 38 and not (36<=temperature<=37):
    print('Лёгкое недомогание')
elif 105 <= davlenie <= 140 and not (110 <= davlenie <= 130):
    print('Лёгкое недомогание')
elif 55 <= pulse <= 110 and not (60 <= pulse <= 100):
    print('Лёгкое недомогание')
# Всё в норме
else:
    print('Нормальное состояние')