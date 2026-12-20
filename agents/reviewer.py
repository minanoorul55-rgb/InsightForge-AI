
import ast


def review_code(plan, generated_code, df_columns):

    allowed_operations = ["max", "min", "sum", "mean", "summary"]

    operation = plan.get("operation")
    numeric_column = plan.get("numeric_column")
    category_column = plan.get("category_column")

    if operation not in allowed_operations:
        return {"approved": False, "message": "Unsupported operation."}

    if operation != "summary":
        if not numeric_column or numeric_column not in df_columns:
            return {"approved": False, "message": "Invalid numeric column."}

    if operation in ["max", "min"]:
        if not category_column or category_column not in df_columns:
            return {"approved": False, "message": "Invalid category column."}

    try:
        tree = ast.parse(generated_code)
    except (SyntaxError, ValueError, TypeError):
        return {"approved": False, "message": "Invalid Python syntax."}

    allowed_methods = {
        "max": {"idxmax"},
        "min": {"idxmin"},
        "sum": {"sum"},
        "mean": {"mean"},
        "summary": {"to_string", "isnull", "sum", "describe",
                    "duplicated", "tolist"}
    }

    allowed_variables = {
        "df", "result", "highest_index", "lowest_index", "print"
    }

    allowed_attributes = {
        "summary": {"shape", "columns", "dtypes"},
        "max": {"loc"},
        "min": {"loc"},
        "sum": set(),
        "mean": set()
    }.get(operation, set())

    try:
        for node in ast.walk(tree):

            if isinstance(node, (
                ast.Import, ast.ImportFrom, ast.FunctionDef,
                ast.ClassDef, ast.Lambda, ast.With, ast.Try,
                ast.Global, ast.Nonlocal, ast.Await, ast.Yield
            )):
                return {
                    "approved": False,
                    "message": "Unsupported code structure detected."
                }

            if isinstance(node, ast.Call):

                if isinstance(node.func, ast.Name):
                    if node.func.id != "print":
                        return {
                            "approved": False,
                            "message": "Unexpected function call."
                        }

                elif isinstance(node.func, ast.Attribute):
                    if node.func.attr not in allowed_methods[operation]:
                        return {
                            "approved": False,
                            "message": "Unexpected method detected."
                        }

                else:
                    return {
                        "approved": False,
                        "message": "Unexpected function call."
                    }

            if isinstance(node, ast.Name):
                if node.id not in allowed_variables:
                    return {
                        "approved": False,
                        "message": f"Unexpected variable: {node.id}"
                    }

            if isinstance(node, ast.Attribute):
                if node.attr not in allowed_methods[operation] | allowed_attributes:
                    return {
                        "approved": False,
                        "message": f"Unexpected attribute: {node.attr}"
                    }

            if isinstance(node, ast.Subscript):
                if isinstance(node.value, ast.Name) and node.value.id == "df":

                    if not isinstance(node.slice, ast.Constant):
                        return {
                            "approved": False,
                            "message": "Invalid column reference."
                        }

                    column = node.slice.value

                    if column not in df_columns:
                        return {
                            "approved": False,
                            "message": "Unknown column reference."
                        }

                    if operation != "summary" and column != numeric_column:
                        return {
                            "approved": False,
                            "message": "Unexpected numeric column."
                        }

    except Exception:
        return {"approved": False, "message": "Code validation failed."}

    return {
        "approved": True,
        "message": "Code review passed successfully!"
    }
