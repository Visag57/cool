import math

def calculate_distance(x1, y1, x2, y2):
    """Вычисляет расстояние между двумя точками по их координатам."""
    return math.hypot(x2 - x1, y2 - y1)

def calculate_triangle_area(a, b, c):
    """Вычисляет площадь треугольника по длинам трех сторон (формула Герона)."""
    p = (a + b + c) / 2
    return math.sqrt(p * (p - a) * (p - b) * (p - c))

ax, ay = map(float, input("Введите координаты точки A (x y): ").split())
bx, by = map(float, input("Введите координаты точки B (x y): ").split())
cx, cy = map(float, input("Введите координаты точки C (x y): ").split())

area = calculate_triangle_area(calculate_distance(ax, ay, bx, by),calculate_distance(bx, by, cx, cy),calculate_distance(cx, cy, ax, ay))

print(f"Площадь треугольника равна: {area:.2f}")
