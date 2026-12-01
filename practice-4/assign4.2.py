import random
def lottory(): 
 numbers = []
 while len(numbers) <7:
    number = random.randint(1, 40)
    if number not in numbers:
       numbers.append(number)
 return numbers
amount = int(input("How many sets of lottry numbers to genrate:"))
for i in range(amount):
   numbers = lottory()
   print(",".join(map(str, numbers)))