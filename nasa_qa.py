

import json
import ollama

# Load NASA reference data
with open("data/nasa_reference_data.json", "r", encoding="utf-8") as file:
    nasa_data = json.load(file)

# Ask the user a question
question = input("Ask a question about NASA data: ")

# Find the requested NASA record
matching_record = None

for record in nasa_data:
    if record.get("date") == "2026-12-31":
        matching_record = record
        break

if matching_record is None:
    print("NASA record not found.")

else:
    # Send only the matching NASA record to Llama
    context = json.dumps(matching_record, indent=2)

    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "system",
                "content": (
                    "Answer using only the NASA reference record provided. "
                    "Do not invent information."
                )
            },
            {
                "role": "user",
                "content": f"""
NASA reference record:
{context}

Question: {question}
"""
            }
        ]
    )

    print("\nAI Answer:")
    print(response["message"]["content"])

