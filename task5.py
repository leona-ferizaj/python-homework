numbers = [1, 2, 3, 4, 5]


def get_even_squares(number_list):
  
    even_squares = [num ** 2 for num in number_list if num % 2 == 0]

    return even_squares


print("\n--- TASK 5: LIST TRANSFORMATION ---")
print(get_even_squares(numbers))