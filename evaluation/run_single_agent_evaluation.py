
import pandas as pd

from evaluation.test_questions import test_questions
from single_agent import analyze_question


# Sample dataset
df = pd.DataFrame({
    "Region": ["North", "South", "East", "West"],
    "Sales": [12000, 18000, 9000, 15000],
    "Profit": [2000, 3500, 1000, 2800]
})

correct = 0

for test in test_questions:

    question = test["question"]

    result = analyze_question(question, df)

    passed = False

    # Check unsupported questions
    if test.get("expected_status") == "rejected":

        passed = (
            result["success"] is False
            and result["message"] == "Unsupported operation."
        )

    # Check supported questions
    elif result["success"]:

        if test["expected_operation"] in ["max", "min"]:

            passed = (
                result.get("category") == test["expected_category"]
                and result.get("value") == test["expected_value"]
            )

        else:

            passed = (
                result.get("value") == test["expected_value"]
            )

    if passed:
        correct += 1

    print("Question:", question)
    print("Status:", "PASS" if passed else "FAIL")
    print("-" * 40)


accuracy = (correct / len(test_questions)) * 100

print("Total Tests:", len(test_questions))
print("Correct:", correct)
print("Accuracy:", accuracy, "%")
