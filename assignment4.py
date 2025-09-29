# File Read & Write Challenge
with open("input.txt", "r") as infile:
    content = infile.read()
modified_content = content.upper()
with open("output.txt", "w") as outfile:
    outfile.write(modified_content)
print("File has been read, modified, and saved to output.txt ")

#Error Handling Lab
filename = input("Enter the filename to read: ")

try:
    with open(filename, "r") as file:
        content = file.read()
        print("File content:\n", content)
except FileNotFoundError:
    print(f"Error: The file '{filename}' does not exist.")
except IOError:
    print(f"Error: Cannot read the file '{filename}'.")
