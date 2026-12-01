try:
    with open("integers.txt", "w", encoding="utf-8") as int_file:
        with open("floats.txt", "w", encoding="utf-8") as float_file:
            while True:
                text = input("Give a number: ")

                try:
                    number = int(text)
                    int_file.write(str(number) + "\n")
                except ValueError:
                    try:
                        number = float(text)
                        float_file.write(str(number) + "\n")
                    except ValueError:
                        print("Not a number. Program ends.")
                        break

except OSError as error:
    print("File error:", error)