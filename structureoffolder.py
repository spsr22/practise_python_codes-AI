import os
import json

def create_folders():
    """
    Prompts the user for a folder name and the number of subfolders to create.
    It then creates the main folder and the specified number of subfolders
    with sequential names (e.g., 01, 02, 03).
    Inside each subfolder, it creates two JSON files: 'input.json' and 'expected_output.json'.
    It also creates 'lookup.json' and 'um_lookup.json' in the main folder.
    """
    # Get the name of the main folder from the user.
    base_folder_name = input("Enter the name of the job under test: ")

    # Get the number of subfolders to create, ensuring it is an integer.
    while True:
        try:
            num_subfolders = int(input("Enter the number of scenario to create: "))
            if num_subfolders > 0:
                break
            else:
                print("Please enter a positive number.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    # Create the main folder if it doesn't already exist.
    if not os.path.exists(base_folder_name):
        print(f"Creating main folder: {base_folder_name}")
        os.makedirs(base_folder_name)
    else:
        print(f"Main folder '{base_folder_name}' already exists.")

    # Data for the JSON files (empty list).
    json_data = []

    # Create lookup files in the base folder.
    try:
        lookup_file_path = os.path.join(base_folder_name, 'lookup.json')
        new_lookup_file_path = os.path.join(base_folder_name, 'new_lookup.json')

        with open(lookup_file_path, 'w') as lookup_file:
            json.dump(json_data, lookup_file, indent=4)
        print(f"  - Created file: {lookup_file_path}")

        with open(new_lookup_file_path, 'w') as new_lookup_file:
            json.dump(json_data, new_lookup_file, indent=4)
        print(f"  - Created file: {new_lookup_file_path}")
    except IOError as e:
        print(f"  - An error occurred while creating files in the main folder: {e}")

    # Create the subfolders and JSON files sequentially.
    for i in range(1, num_subfolders + 1):
        # Format the number with a leading zero if it's a single digit.
        folder_name = f"{i:02d}"
        folder_path = os.path.join(base_folder_name, folder_name)

        # Create the subfolder.
        try:
            os.makedirs(folder_path, exist_ok=True)
            print(f"  - Created subfolder: {folder_name}")

            # Define the file paths for the JSON files.
            input_file_path = os.path.join(folder_path, 'input.json')
            expected_output_file_path = os.path.join(folder_path, 'expected_output.json')

            # Create and write to input.json.
            with open(input_file_path, 'w') as input_file:
                json.dump(json_data, input_file, indent=4)
            print(f"    - Created file: {input_file_path}")

            # Create and write to expected_output.json.
            with open(expected_output_file_path, 'w') as output_file:
                json.dump(json_data, output_file, indent=4)
            print(f"    - Created file: {expected_output_file_path}")
            
        except FileExistsError:
            print(f"  - Subfolder '{folder_name}' already exists. Skipping creation.")
        except IOError as e:
            print(f"  - An error occurred while creating files in '{folder_name}': {e}")
            
    print("Folder and file creation complete.")

if __name__ == "__main__":
    create_folders()
