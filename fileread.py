# File Read & Write Challenge 🖋️

def modify_file(input_file, output_file):
    try:
        # Step 1: Read the original file
        with open(input_file, "r") as f:
            content = f.read()

        # Step 2: Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Step 3: Write modified content to a new file
        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f"✅ File has been read from '{input_file}' and written to '{output_file}'")

    except FileNotFoundError:
        print(f"❌ The file '{input_file}' was not found.")
    except Exception as e:
        print(f"⚠️ An error occurred: {e}")


# Example usage
modify_file("input.txt", "output.txt")
