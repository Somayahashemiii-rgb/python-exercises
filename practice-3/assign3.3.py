points = int(input("Inter your points:"))
if points <= 1:
    grade = 0 
elif points <= 3:
    grade = 1
elif points <= 5:
    grade = 2
elif points <= 7:
    grade = 3
elif points <= 9:
    grade = 4
else:
    grade = 5
print("Grade:", grade)