from utils import calc_consumption
distance = float(input("Enter trip length in km: "))
price = float(input("Enter fuel price/liter: "))
consumption = float(input("Enter fuel consumption/100 km: "))
calc_consumption(consumption, price, distance)