a, b, c = map(int, input("Введите стороны(через пробел): ").split())
              
if a == b == c:
    print("Равносторонний")
elif a == b or b == c or a == c:
    print("Равнобедренный")
else:
    print("Разносторонний")