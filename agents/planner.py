import re


def create_plan(question, numeric_columns, categorical_columns):

    question = question.lower().strip()

    plan = {
        "question": question,
        "operation": None,
        "numeric_column": None,
        "category_column": None
    }

    # =====================================
    # 1. NUMERIC COLUMN DETECTION
    # =====================================

    for column in sorted(numeric_columns, key=len, reverse=True):
        if column.lower() in question:
            plan["numeric_column"] = column
            break

    if (
        plan["numeric_column"] is None
        and len(numeric_columns) == 1
    ):
        plan["numeric_column"] = numeric_columns[0]

    # =====================================
    # 2. CATEGORICAL COLUMN DETECTION
    # =====================================

    for column in sorted(categorical_columns, key=len, reverse=True):
        if column.lower() in question:
            plan["category_column"] = column
            break

    # =====================================
    # 3. SUMMARY INTENT DETECTION
    # =====================================

    summary_patterns = [
        r"\b(summary|summarize|describe|overview|profile)\b",
        r"\b(dataset information|dataset details)\b",
        r"\b(how many|number of|count of)\b.*\b(rows?|records?)\b",
        r"\b(rows?|records?)\b.*\b(how many|number|count)\b",
        r"\b(available|list|show|what are|which are)\b.*\b(columns?|fields?)\b",
        r"\b(columns?|fields?)\b.*\b(available|list|show)\b",
        r"\b(column names|field names)\b"
    ]

    if any(
        re.search(pattern, question)
        for pattern in summary_patterns
    ):
        plan["operation"] = "summary"

    # =====================================
    # 4. MAXIMUM DETECTION
    # =====================================

    elif any(word in question for word in [
        "highest",
        "maximum",
        "max",
        "most",
        "largest",
        "top"
    ]):
        plan["operation"] = "max"

    # =====================================
    # 5. MINIMUM DETECTION
    # =====================================

    elif any(word in question for word in [
        "lowest",
        "minimum",
        "min",
        "least",
        "smallest"
    ]):
        plan["operation"] = "min"

    # =====================================
    # 6. SUM DETECTION
    # =====================================

    elif any(word in question for word in [
        "total",
        "sum",
        "overall"
    ]):
        plan["operation"] = "sum"

    # =====================================
    # 7. AVERAGE DETECTION
    # =====================================

    elif any(word in question for word in [
        "average",
        "mean",
        "avg"
    ]):
        plan["operation"] = "mean"

    # =====================================
    # 8. UNKNOWN OPERATION
    # =====================================

    else:
        plan["operation"] = "unknown"

    # =====================================
    # 9. DEFAULT CATEGORY FOR MAX/MIN
    # =====================================

    if (
        plan["operation"] in ["max", "min"]
        and plan["category_column"] is None
        and categorical_columns
    ):
        plan["category_column"] = categorical_columns[0]

    return plan
