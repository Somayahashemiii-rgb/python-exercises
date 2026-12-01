def cel_2_fah(celsius):
    farenheit = celsius * 9 / 5 + 32 
    return round(farenheit, 1)


def fah_2_cel(farenheit):
    celsius = (farenheit - 32) * 5 /9
    return round(celsius, 1)


c= float(input("Enter Celsius: "))
print(cel_2_fah(c))

f = float(input("Enter farenheit: "))
print(fah_2_cel(f))