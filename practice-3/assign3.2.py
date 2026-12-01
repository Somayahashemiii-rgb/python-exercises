number1 = int(input("Inter a number"))
number2 = int(input("Inter another number"))
number3 = int(input("Inter the thie number"))
if number1 >= number2 and number1 >= number3:
    larget = number1
elif number2 > number1 and number2 > number3:
    largest = number2
else:
    largest = number3
print("max value", largest)