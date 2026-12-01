import math

def calculate_distance(x1, y1, x2, y2):
    d = math.sqrt((x1-x2)**2 + (y1-y2)**2)

    return d
x1, y1 = map(float, input("Введите координаты первой точки x y:").split())
x2, y2 = map(float, input("Введите координаты второй точки x y:").split())
result = calculate_distance(x1, y1, x2, y2)
print(f"Расстояние между точками: {result:.2f}")
