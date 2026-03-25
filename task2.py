
values = ["10", "20", "abc", "40"]


def safe_convert_to_int(string_list):

    converted_values = []

    for item in string_list:
        try:
            converted_values.append(int(item))
        except ValueError:
            continue

    return converted_values



print("\n--- TASK 2: SAFE DATA CONVERSION ---")
print(safe_convert_to_int(values))