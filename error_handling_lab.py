# Error Handling Lab 🧪

def read_file():
    # Step 1: Ask the user for a filename
    filename = input("Enter the filename you want to read: ")

    try:
        # Step 2: Try to open and read the file
        with open(filename, "r") as f:
            content = f.read()
            print("\n✅ File content:\n")
            print(content)

    except FileNotFoundError:
        print(f"\n❌ Error: The file '{filename}' was not found.")
    except PermissionError:
        print(f"\n⚠️ Error: You don’t have permission to read '{filename}'.")
    except Exception as e:
        print(f"\n⚡ Unexpected error: {e}")


# Run the program
read_file()
