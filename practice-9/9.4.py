names = ["apple", "banana", "cherry", "grape", "lemon"]

while True:
    try:
        index = int(input("Which index do you want to change (0-4)? "))
        new_text = input("Enter the new text: ")
        names[index] = new_text
        break
    except IndexError:
        print("Invalid index, please try again.")
    except ValueError:
        print("Please enter a number.")

print(names)