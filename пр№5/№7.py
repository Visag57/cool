FUEL_PRICE = 49.5
BASE_DISTANCE = 100

def calculate_fuel(distance, consumption):
    """Вычисляет необходимый объем бензина в литрах."""
    return distance * (consumption / BASE_DISTANCE)

def calculate_cost(fuel_liters, price=FUEL_PRICE):
    """Вычисляет итоговую стоимость поездки в рублях."""
    return fuel_liters * price

distance_km = float(input("Введите расстояние поездки (км): "))
consumption_per_100km = float(input("Введите расход топлива (л на 100 км): "))

fuel_needed = calculate_fuel(distance_km, consumption_per_100km)
total_cost = calculate_cost(fuel_needed)

print(f"Потребуется бензина: {fuel_needed:.2f} л")
print(f"Стоимость поездки: {total_cost:.2f} руб.")
