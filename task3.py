def withdraw(balance, amount):

    if amount < 0:
        raise ValueError("Amount cannot be negative.")

    if amount > balance:
        raise ValueError("Amount cannot be greater than balance.")

    return balance - amount


print("\n--- TASK 3: CUSTOM ERROR HANDLING ---")

print(withdraw(100, 30))

try:
    print(withdraw(100, 150))
except ValueError as error:
    print("Error:", error)