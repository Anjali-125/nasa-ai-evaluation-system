
import json


# Step 1: Load NASA reference data
with open("data/nasa_reference_data.json", "r", encoding="utf-8") as file:
    nasa_data = json.load(file)


# Step 2: Find the NASA title using a date
def get_nasa_title(date):
    for record in nasa_data:
        if record["date"] == date:
            return record["title"]

    return None


# Step 3: Load evaluation test cases
with open("data/evaluation_dataset.json", "r", encoding="utf-8") as file:
    evaluation_data = json.load(file)


print("Starting AI evaluation...")


# Step 4: Use NASA reference data
ai_answers = {
    1: get_nasa_title("2026-12-31"),
    2: "2026-12-31",
    3: "Yes"
}


# Step 5: Compare answers
passed = 0
failed = 0

for test in evaluation_data:

    test_id = test["test_id"]
    expected = test["expected_answer"]
    actual = ai_answers[test_id]

    print("\nTest ID:", test_id)
    print("Expected:", expected)
    print("Actual:", actual)

    if actual is not None and actual.strip().lower() == expected.strip().lower():
        print("Result: PASS")
        passed += 1
    else:
        print("Result: FAIL")
        failed += 1


# Step 6: Evaluation summary
total = len(evaluation_data)

print("\n===== Evaluation Summary =====")
print("Total tests:", total)
print("Passed:", passed)
print("Failed:", failed)

if total > 0:
    accuracy = (passed / total) * 100
    print("Accuracy:", round(accuracy, 2), "%")
