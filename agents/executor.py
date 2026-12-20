
import pandas as pd


def execute_plan(plan, df):

    try:
        operation = plan.get("operation")
        numeric_column = plan.get("numeric_column")
        category_column = plan.get("category_column")

        if operation not in ["max", "min", "sum", "mean", "summary"]:
            return {"success": False, "message": "Unsupported operation."}

        # Dataset summary does not require numeric columns
        if operation == "summary":

            numeric_data = df.select_dtypes(include="number")
            categorical_data = df.select_dtypes(
                include=["object", "category", "bool"]
            )

            result = {
                "rows": int(df.shape[0]),
                "columns": int(df.shape[1]),
                "column_names": df.columns.tolist(),
                "data_types": {
                    str(col): str(dtype)
                    for col, dtype in df.dtypes.items()
                },
                "missing_values": {
                    str(col): int(value)
                    for col, value in df.isnull().sum().items()
                },
                "numeric_summary": (
                    numeric_data.describe().round(2).to_dict()
                ),
                "categorical_summary": (
                    categorical_data.describe().to_dict()
                    if not categorical_data.empty else {}
                ),
                "duplicate_rows": int(df.duplicated().sum())
            }

            return {
                "success": True,
                "operation": "summary",
                "column": None,
                "result": result
            }

        if not numeric_column or numeric_column not in df.columns:
            return {"success": False, "message": "Numeric column not found."}

        if not pd.api.types.is_numeric_dtype(df[numeric_column]):
            return {"success": False, "message": "Selected column is not numeric."}

        valid_data = df[df[numeric_column].notna()]

        if valid_data.empty:
            return {"success": False, "message": "No valid numeric values found."}

        if operation in ["max", "min"]:

            if not category_column or category_column not in df.columns:
                return {"success": False, "message": "Category column not found."}

            position = (
                valid_data[numeric_column].to_numpy().argmax()
                if operation == "max"
                else valid_data[numeric_column].to_numpy().argmin()
            )

            row = valid_data.iloc[position]

            result = {
                "category": str(row[category_column]),
                "value": float(row[numeric_column])
            }

        elif operation == "sum":
            result = {"value": float(valid_data[numeric_column].sum())}

        elif operation == "mean":
            result = {"value": float(valid_data[numeric_column].mean())}

        return {
            "success": True,
            "operation": operation,
            "column": numeric_column,
            "result": result
        }

    except Exception as e:
        return {
            "success": False,
            "message": f"Execution error: {str(e)}"
        }
