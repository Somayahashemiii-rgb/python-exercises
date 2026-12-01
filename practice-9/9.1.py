fruits = ["apple", "banana", "orange", "grape"]

try:
    fruits[4] = "starberry"

except IndexError:
    print ("Error: this index does not exist.")
    print(fruits)