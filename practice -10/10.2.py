try:
    counts = {}
    total = 0

    with open("names.txt", "r", encoding="utf-8") as file:
        for line in file:
            name = line.strip()
            if name != "":
                total = total + 1
                counts[name] = counts.get(name, 0) + 1

    print("Total names:", total)

    for name in sorted(counts):
        print(name, counts[name])

except FileNotFoundError:
    print("The file names.txt was not found.")
except UnicodeDecodeError:
    print("The file is not UTF-8 text.")
except OSError as error:
    print("File error:", error)