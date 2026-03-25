records = [
    {"user_id": 1, "age": 25, "email": "test@gmail.com"},
    {"user_id": 2, "age": -5, "email": "invalid-email"},
    {"user_id": None, "age": 30, "email": "user@mail.com"}
]


def validate_records(record_list):
  
     invalid_records = []

     for record in record_list:
        reasons = []

        if record["user_id"] is None:
            reasons.append("user_id must not be None")

        if record["age"] <= 0:
            reasons.append("age must be positive")

        if "@" not in record["email"]:
            reasons.append("email must contain '@'")

        if reasons:
            invalid_records.append({
                "record": record,
                "reasons": reasons
            })

     return invalid_records



print("\n--- TASK 7: DATA QUALITY CHECK ---")

for item in validate_records(records):
    print(item)