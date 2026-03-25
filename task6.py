def process_file(file_name):
  

    try:
        with open(file_name, "r") as file:
            lines = file.readlines()

        total_lines = len(lines)
        empty_lines = 0

        for line in lines:
            if line.strip() == "":
                empty_lines += 1

        return total_lines, empty_lines

    except FileNotFoundError:
        print("Error: File not found.")
        return None



print("\n--- TASK 6: FILE PROCESSING ---")
result = process_file("data.txt")

if result:
    total, empty = result
    print("Total lines:", total)
    print("Empty lines:", empty)