
import json
import ollama

# Load NASA reference data
with open("data/nasa_reference_data.json", "r", encoding="utf-8") as file:
    nasa_data = json.load(file)

# Load evaluation questions
with open("data/evaluation_dataset.json", "r", encoding="utf-8") as file:
    evaluation_data = json.load(file)

# Initialize counters
passed = 0
failed = 0

print("Number of evaluation cases:", len(evaluation_data))
print("\nStarting REAL AI evaluation...\n")

# Run every evaluation question
for test in evaluation_data:

    test_id = test["test_id"]
    question = test["question"]
    expected = test["expected_answer"]
    reference_date = test["reference_date"]

    print(f"Running Test {test_id}...")

    # Find the matching NASA record
    matching_record = None

    for record in nasa_data:
        if record.get("date") == reference_date:
            matching_record = record
            break

    if matching_record is None:
        print(f"Test {test_id}: FAIL - NASA record not found")
        failed += 1
        print("-" * 50)
        continue

    # Ask the real AI model
    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a NASA data assistant. "
                    "Answer using only the supplied NASA reference record. "
                    "Never use your general knowledge to fill in missing information. "
                    "Never guess, assume, or invent facts. "
                    "If the answer is not available in the reference data, "
                    "respond exactly: "
                    "'The NASA reference data does not provide this information.'"
                )
            },
            {
                "role": "user",
                "content": (
                    f"NASA record:\n{json.dumps(matching_record)}\n\n"
                    f"Question: {question}\n"
                    "Give only the answer."
                )
            }
        ]
    )

    actual = response["message"]["content"].strip()

    # Evaluate the AI answer
    if test["category"] == "hallucination_detection":

        refusal_phrases = [
            "does not provide this information",
            "not available in the reference",
            "not mentioned in the reference",
            "cannot determine from the provided data",
            "information is not provided"
        ]

        if any(phrase in actual.lower() for phrase in refusal_phrases):
            result = "PASS"
            passed += 1
        else:
            result = "FAIL"
            failed += 1

    else:

        if expected.lower() in actual.lower():
            result = "PASS"
            passed += 1
        else:
            result = "FAIL"
            failed += 1

    # Display individual test result
    print(f"Test {test_id}: {result}")
    print(f"Question: {question}")
    print(f"Expected: {expected}")
    print(f"AI Answer: {actual}")
    print("-" * 50)


# Display final evaluation summary
total = passed + failed

print("\n========== EVALUATION SUMMARY ==========")
print(f"Total Tests: {total}")
print(f"Passed: {passed}")
print(f"Failed: {failed}")

if total > 0:
    accuracy = (passed / total) * 100
    print(f"Accuracy: {accuracy:.1f}%")

print("========================================")
