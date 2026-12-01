SEATS_PER_COMPARTMENT = 4

number_place = int(input("Введите номер места:"))
if 1 <= number_place <= 36:
    print((number_place - 1)// SEATS_PER_COMPARTMENT + 1)
else:
    print("Таких мест нет")