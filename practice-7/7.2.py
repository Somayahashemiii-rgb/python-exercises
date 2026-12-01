class Cat:
    def __init__(self, name, color):
        self.name = name
        self.color = color
    def meow(self):
        print(f"{self.name} says: meoooow")
    def __str__(self):
        return f"{self.name}, color: {self.color}"
cat1 = Cat("Kit", "black")
cat2 = Cat("Kat", "white")
print(cat1)
print(cat2)
cat1.meow()
cat2.meow()