def show_info():
    print("I am utils.info")

def subtract(a, b):
    return a - b

def average (a, b, c):
    return round((a  + b + c) / 3, 1)

def calc_consumption(consumption, price, distance):
    liters = distance * consumption / 100
    cost = liters * price
    print(f"Fuel consumed: {liters:.2f} liters")
    print(f"Cost: {cost:.2f} €")