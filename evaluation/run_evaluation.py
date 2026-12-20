
import pandas as pd

from evaluation.test_questions import test_questions
from agents.planner import create_plan
from agents.executor import execute_plan

# Sample dataset
df = pd.DataFrame({
    "Region": ["North", "South", "East", "West"],
    "Sales": [12000, 18000, 9000, 15000],
    "Profit": [2000, 3500, 1000, 2800]
})

numeric_columns = df.select_dtypes(include="number").columns.tolist()
categorical_columns = df.select_dtypes(
    include=["object", "category"]
).columns.tolist()

correct = 0

for test in test_questions:
    plan = create_plan(
        test["question"],
        numeric_columns,
        categorical_columns
    )

    result = execute_plan(plan, df)

    passed = False

    if test.get("expected_status") == "rejected":
        passed = (
            plan["operation"] == "unknown"
            and result["success"] is False
            and result["message"] == "Unsupported operation."
        )

    elif result["success"]:
        actual = result["result"]

        if test["expected_operation"] in ["max", "min"]:
            passed = (
                actual.get("category") == test["expected_category"]
                and actual.get("value") == test["expected_value"]
            )
        else:
            passed = (
                actual.get("value") == test["expected_value"]
            )

        actual = result["result"]

        if test["expected_operation"] in ["max", "min"]:
            passed = (
                actual.get("category") == test["expected_category"]
                and actual.get("value") == test["expected_value"]
            )
        else:
            passed = (
                actual.get("value") == test["expected_value"]
            )

    if passed:
        correct += 1

    print("Question:", test["question"])
    print("Status:", "PASS" if passed else "FAIL")
    print("-" * 40)

accuracy = (correct / len(test_questions)) * 100

print("Total Tests:", len(test_questions))
print("Correct:", correct)
print("Accuracy:", accuracy, "%")

