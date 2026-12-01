import random
class Car:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price= price
    def __str__(self):
        return f"{self.brand} {self.model} {self.price}"
car1 = Car("Skoda", "Octavia", 3000) 
car2 = Car("Audi", "A4", 4000)
car3 = Car("Volvo", "V70", 5000)
print(car1)
print(car2)
print(car3)
total_price = car1.price + car2.price + car3.price
print(f"Total price of the cars is {total_price}")


brands =["Audi", "BMW", "Ford", "Opel", "Skoda", "Volvo", "VW"]
cars =[]
for i in range(5):
    brand = random.choice(brands)
    price = random.randint(1000, 10000)
    car = Car(brand, "", price)
    cars.append(car)
for car in cars:
    print(car)