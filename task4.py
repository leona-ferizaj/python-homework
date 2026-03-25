text = "Data engineering is powerful and data pipelines are important"


def process_text(text):
  

    count = text.lower().count("data")
    updated_text = text.replace("Data", "DATA").replace("data", "DATA")

    return count, updated_text



print("\n--- TASK 4: WORKING WITH STRINGS ---")
count, updated = process_text(text)
print("Count:", count)
print("Updated text:", updated)