
import re


def create_plan(question, numeric_columns, categorical_columns):

    question = question.lower().strip()

    plan = {
        "question": question,
        "operation": None,
        "numeric_column": None,
        "category_column": None
    }

    # Detect numeric column (longest matching name first)
    for column in sorted(numeric_columns, key=len, reverse=True):
        if re.search(
            r"(?<!\w)" + re.escape(column.lower()) + r"(?!\w)",
            question
        ):
            plan["numeric_column"] = column
            break
    # Default numeric column when only one exists
    if (
            plan["numeric_column"] is None
            and len(numeric_columns) == 1
    ):
        plan["numeric_column"] = numeric_columns[0]

    # Detect categorical column
    for column in sorted(categorical_columns, key=len, reverse=True):
        if re.search(
            r"(?<!\w)" + re.escape(column.lower()) + r"(?!\w)",
            question
        ):
            plan["category_column"] = column
            break

    # Detect operation
    if any(word in question for word in [
        "summary", "summarize", "describe",
        "overview", "dataset information",
        "dataset details", "profile"
    ]):
        plan["operation"] = "summary"

    elif any(word in question for word in [
        "highest", "maximum", "max", "most", "largest", "top"
    ]):
        plan["operation"] = "max"

    elif any(word in question for word in [
        "lowest", "minimum", "min", "least", "smallest"
    ]):
        plan["operation"] = "min"

    elif any(word in question for word in [
        "total", "sum", "overall"
    ]):
        plan["operation"] = "sum"

    elif any(word in question for word in [
        "average", "mean", "avg"
    ]):
        plan["operation"] = "mean"

    else:
        plan["operation"] = "unknown"


    # Default category for max/min
    if (
        plan["operation"] in ["max", "min"]
        and plan["category_column"] is None
        and categorical_columns
    ):
        plan["category_column"] = categorical_columns[0]

    return plan
