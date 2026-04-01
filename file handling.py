# File Handling in One Code

# Step 1: Create & Write
with open("sample.txt", "w") as file:
    file.write("Welcome to Python File Handling\n")

# Step 2: Append Data
with open("sample.txt", "a") as file:
    file.write("This line is added later.\n")

# Step 3: Read File
with open("sample.txt", "r") as file:
    content = file.read()
    print("File Content:\n")
    print(content)