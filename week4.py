# File Read & Write Challenge 🖋️
try:
    # Open file to read
    with open("input.txt", "r") as infile:
        content = infile.read()

    # Modify content (make uppercase for example)
    modified_content = content.upper()

    # Write to a new file
    with open("output.txt", "w") as outfile:
        outfile.write(modified_content)

    print("✅ File processed successfully! Check 'output.txt'.")

except FileNotFoundError:
    print("⚠️ The file 'input.txt' does not exist.")




# Error Handling Lab 🧪
filename = input("Enter the filename: ")

try:
    with open(filename, "r") as file:
        content = file.read()
        print("\n✅ File content:\n")
        print(content)

except FileNotFoundError:
    print(f"⚠️ Sorry, the file '{filename}' was not found.")
except PermissionError:
    print(f"🚫 You don’t have permission to read '{filename}'.")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")
