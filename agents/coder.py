
def generate_code(plan):

    operation = plan.get("operation")
    numeric_column = plan.get("numeric_column")
    category_column = plan.get("category_column")

    if operation in ["max", "min"]:

        if not numeric_column or not category_column:
            return "# Missing numeric or category column."

        function = "idxmax" if operation == "max" else "idxmin"

        code = f"""
highest_index = df[{numeric_column!r}].{function}()
result = df.loc[highest_index]

print(result[{category_column!r}])
print(result[{numeric_column!r}])
"""

    elif operation in ["sum", "mean"]:

        if not numeric_column:
            return "# Numeric column is missing."

        method = "sum" if operation == "sum" else "mean"

        code = f"""
result = df[{numeric_column!r}].{method}()
print(result)
"""

    elif operation == "summary":

        code = """
print("DATASET SUMMARY")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
print("\\nColumn Names:")
print(df.columns.tolist())
print("\\nData Types:")
print(df.dtypes.to_string())
print("\\nMissing Values:")
print(df.isnull().sum().to_string())
print("\\nDescriptive Statistics:")
print(df.describe(include="all").to_string())
print("\\nDuplicate Rows:", df.duplicated().sum())
"""

    else:
        code = "# Unsupported operation."

    return code
