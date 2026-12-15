#Следуй правилам
num = int(input("Введите натуральное число: "))
current_num = 1

while current_num <= num:
    if (5 <= current_num <= 9) or (17 <= current_num <= 37) or (78 <= current_num <= 87):
        current_num += 1
    else:
        print(current_num)
        current_num += 1
        