import os

def modify_content(content):
    """this function modify the content of the file by converting all characters to uppercase."""
    return content.upper()  

def main():
    # we will ask user for filename
    filename = input("Enter the filename to read from: ")

    try:
        # Attempt to read the file
        with open(filename, 'r') as file:
            content = file.read()
        print(f"File '{filename}' read successfully.")
    
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return
    except PermissionError:
        print(f"Error: You don't have permission to read '{filename}'.")
        return
    except OSError as e:
        print(f"OS Error: {e.strerror} when accessing the file '{filename}'.")
        return
    except Exception as e:
        print(f"Unexpected error occurred: {e}")
        return

    # we will call a function to modify the content
    modified_content = modify_content(content)

    # generate output filename
    base_filename, ext = os.path.splitext(filename)
    output_filename = f"output_{base_filename}{ext}"

    try:
        # attempt to write to a new file
        with open(output_filename, 'w') as outfile:
            outfile.write(modified_content)
        print(f"Modified content written to '{output_filename}' successfully.")
    
    except PermissionError:
        print(f"Error: You don't have permission to write to '{output_filename}'.")
    except OSError as e:
        print(f"OS Error: {e.strerror} when writing to '{output_filename}'.")
    except Exception as e:
        print(f"Unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
