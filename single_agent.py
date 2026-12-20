
import pandas as pd


def analyze_question(question, df):

    question = question.lower()

    # Step 1: Identify numeric columns
    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    # Step 2: Identify categorical columns
    categorical_columns = df.select_dtypes(
        include=["object", "category", "str"]
    ).columns.tolist()

    # Step 3: Identify the numeric

    # Step 1: Identify operation first
    if "highest" in question or "maximum" in question:
        operation = "max"

    elif "lowest" in question or "minimum" in question:
        operation = "min"

    elif "total" in question or "sum" in question:
        operation = "sum"

    elif "average" in question or "mean" in question:
        operation = "mean"

    else:
        return {
            "success": False,
            "message": "Unsupported operation."
        }

    numeric_column = None

    for column in numeric_columns:
        if column.lower() in question:
            numeric_column = column
            break

    if numeric_column is None:
        return {
            "success": False,
            "message": "Numeric column not found."
        }

    # Step 5: Perform analysis
    if operation == "max":
        index = df[numeric_column].idxmax()
        value = df.loc[index, numeric_column]

    elif operation == "min":
        index = df[numeric_column].idxmin()
        value = df.loc[index, numeric_column]

    elif operation == "sum":
        value = df[numeric_column].sum()

    elif operation == "mean":
        value = df[numeric_column].mean()

    # Step 6: Return result
    result = {
        "success": True,
        "operation": operation,
        "column": numeric_column,
        "value": float(value)
    }

    if operation in ["max", "min"]:
        category_column = (
            categorical_columns[0]
            if categorical_columns else None
        )

        if category_column is None:
            return {
                "success": False,
                "message": "Category column not found."
            }

        result["category"] = str(
            df.loc[index, category_column]
        )

    return result

if __name__ == "__main__":

    df = pd.DataFrame({
        "Region": ["North", "South", "East", "West"],
        "Sales": [12000, 18000, 9000, 15000],
        "Profit": [2000, 3500, 1000, 2800]
    })

    question = "What is the maximum profit?"

    result = analyze_question(question, df)

    print("User Question:", question)
    print("Single-Agent Result:", result)

