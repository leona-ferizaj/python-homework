def number_generator(n):
    """
    Generate numbers from 1 to n.
    """

    for i in range(1, n + 1):
        yield i


print("\n--- BONUS 2: GENERATOR ---")
for number in number_generator(5):
    print(number)