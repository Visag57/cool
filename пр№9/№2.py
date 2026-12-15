#Сколько ждать
between = 0
count = False # наш флаг, считаем после Александры

while True: # начинаем цикл
    name = input("Введите участников по списку: ")

    if name =="Александра":
        count = True
    elif name == "Левон":
        break
    elif count:
        between +=1
print("Столько людей между Александрой и Левоном: ", between)