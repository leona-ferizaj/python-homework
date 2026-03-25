transactions = [
    {"id": 1, "amount": 120, "status": "completed"},
    {"id": 2, "amount": -20, "status": "completed"},
    {"id": 3, "amount": 50, "status": "failed"},
    {"id": 4, "amount": 200, "status": "completed"}
]


def filter_valid_transactions(transaction_list):
  

    valid_transactions = []

    for transaction in transaction_list:
        if transaction["amount"] > 0 and transaction["status"] == "completed":
            valid_transactions.append(transaction)

    return valid_transactions



print("\n--- TASK 1: TRANSACTION FILTER ---")
print(filter_valid_transactions(transactions))