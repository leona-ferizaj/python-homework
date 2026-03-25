numbers = [1, 2, 3, 4, 5, 6, 7, 8]


def get_even_numbers(num_list):
    """
    Return only even numbers using lambda and filter.
    """

    return list(filter(lambda x: x % 2 == 0, num_list))


print("\n--- BONUS 3: LAMBDA + FILTER ---")
print(get_even_numbers(numbers))