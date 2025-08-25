test_file = "file.txt"

filename = input("Enter the name of the file to read: ")

try:
    with open(filename, "r") as infile:
        content = infile.read()
        print("\n File read successfully! \n")

    modified_content = content.upper()

    new_filename = "modified_" + filename
    with open(new_filename, "w") as outfile:
        outfile.write(modified_content)

    print(f" Modified content written to '{new_filename}'")

except FileNotFoundError:
    print("X Error: File not found. Please check the filename and try again.")
except PermissionError:
    print("X Error: You don’t have permission to read this file.")
except Exception as e:
    print(f"X An unexpected error occurred: {e}")
