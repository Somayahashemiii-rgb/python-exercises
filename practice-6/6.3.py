names= []
name = input("Enter student name: ")
while name != "":
    names.append(name)
    name = input("Enter student name:")
print("Number of students:", len(names))
print("Students:", ", ".join(names))