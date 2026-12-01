cars = [
    {"reg": "KLM-482", "make": "Skoda"},
    {"reg": "ABC-123", "make": "Toyota"},
    {"reg": "XYZ-907", "make": "Volvo"},
    {"reg": "DEF-556", "make": "Audi"},
    {"reg": "JKL-031", "make": "Ford"},
    {"reg": "GHI-764", "make": "BMW"},
    {"reg": "MNO-219", "make": "Skoda"},
    {"reg": "PQR-348", "make": "Honda"},
    {"reg": "STU-675", "make": "Tesla"},
    {"reg": "BCD-890", "make": "Volvo"},
]

print("Sorted by make:")
for car in sorted(cars, key=lambda c: (c["make"], c["reg"])):
    print(f'{car["make"]} - {car["reg"]}')

print("\nSorted by registration number:")
for car in sorted(cars, key=lambda c: c["reg"]):
    print(f'{car["make"]} - {car["reg"]}')