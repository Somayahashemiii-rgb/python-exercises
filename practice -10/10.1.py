try:
    with open ("lastnames.txt", "w", encoding="utf-8") as file:
     while True:
      name = input("Last name: ")
      if name == "":
        break
      file.write(name + "\n")


    with open ("lastnames.txt", "r", encoding="utf-8") as file:
         print("names in the file:")
         for line in file:
          print(line.strip())

except OSError as error:
 print ("File error:", error)