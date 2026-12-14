#счетчик четных чисел
even_count = 0
#вводим 10 чисел по очереди
for i in range(10):
    #просим ввести число
    num = int(input("Введите целое число: "))
    if num % 2 == 0:
        even_count +=1
if even_count == 10:
    print("YES")
else:
    print("NO")