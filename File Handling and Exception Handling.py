def process_file_with_error_handling():
    """
    A program to read a file, convert its content to uppercase,
    and write the result to a new file.
    """
    while True:
        try:
            source_filename = input("Enter the name of the file to read (or 'quit' to exit): ")

            if source_filename.lower() == 'quit':
                print("Exiting the program.")
                break

            destination_filename = f"modified_{source_filename}"

            with open(source_filename, 'r') as file_to_read:
                original_content = file_to_read.read()

            modified_content = f"--- MODIFIED CONTENT ---\n\n{original_content.upper()}"

            with open(destination_filename, 'w') as file_to_write:
                file_to_write.write(modified_content)

            print(f"\nSuccess! The modified content has been written to '{destination_filename}'.")
            break

        except FileNotFoundError:
            print(f"Error: The file '{source_filename}' was not found. Please check the filename and try again.")
            
        except IOError as e:
            print(f"Error: An issue occurred while accessing the file. Details: {e}")

        except Exception as e:
            print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    process_file_with_error_handling()