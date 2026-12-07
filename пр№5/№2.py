"""Программа для расчета индекса массы тела (ИМТ)."""
weight , height = map(float, input("Введите вес(кг) и рост(м) через пробел: ").split())
IMT = weight/ (height * height)

print(f"Ваш ИМТ: {IMT:.1f}")
