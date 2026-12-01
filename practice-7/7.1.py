class Human:
    def __init__(self, name, age):
     self.name = name
     self.age = age

    def __str__(self):
     return f"Name: {self.name} , Age: {self.age}"

h1 = Human("Adam", 18)
h2 = Human("Eve", 18)
print(h1)
print(h2)