USD_TO_RUB = 95.50
def convert_usd_to_rub(amount_usd):

    return amount_usd * USD_TO_RUB
amount = float(input("Введите сумму в долларах: "))
rub = convert_usd_to_rub(amount)
print(f"{amount:.2f} USD = {rub:.2f} руб.")