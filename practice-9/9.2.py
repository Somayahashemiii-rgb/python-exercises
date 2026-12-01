import os 
root = "C:\\"

try:
    for name in os.listdir(root):
        print(name)
except PermissionError:
    print("No permission to read the folder.")

try:
    f = open("C:\\ayho.txt", "w" )
    f .write ("Hello")
    f.close()
    print("File created")
except PermissionError:
    print("Error: no permission to creat the file")