with open("example.txt", "w") as file:
    file.write("Hello my name is Faith\n")
    file.write("I love coding in python\n")
    file.write("I'm 22 years old\n")

filename = input("Enter the filename to read: ")

try:
    with open(filename, "r") as file:
        content = file.read()

    modified_content = content.upper()

    with open("modified.txt", "w") as file:
        file.write(modified_content)

    print("File read and modified successfully!")

except FileNotFoundError:
    print("Error: File does not exist.")

except IOError:
    print("Error: File cannot be read.")