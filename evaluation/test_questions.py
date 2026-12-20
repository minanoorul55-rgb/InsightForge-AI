
test_questions = [
    {
        "question": "What is the total sales?",
        "expected_operation": "sum",
        "expected_column": "Sales",
        "expected_value": 54000
    },
    {
        "question": "What is the average sales?",
        "expected_operation": "mean",
        "expected_column": "Sales",
        "expected_value": 13500
    },
    {
        "question": "Which region had the highest sales?",
        "expected_operation": "max",
        "expected_column": "Sales",
        "expected_category": "South",
        "expected_value": 18000
    },
    {
        "question": "Which region had the lowest sales?",
        "expected_operation": "min",
        "expected_column": "Sales",
        "expected_category": "East",
        "expected_value": 9000
    },
    {
        "question": "What is the total profit?",
        "expected_operation": "sum",
        "expected_column": "Profit",
        "expected_value": 9300
    },

    {
        "question": "What is the maximum profit?",
        "expected_operation": "max",
        "expected_column": "Profit",
        "expected_category": "South",
        "expected_value": 3500
    },
    {
        "question": "What is the minimum profit?",
        "expected_operation": "min",
        "expected_column": "Profit",
        "expected_category": "East",
        "expected_value": 1000
    },
    {
        "question": "What is the average profit?",
        "expected_operation": "mean",
        "expected_column": "Profit",
        "expected_value": 2325
    },
    {
        "question": "What is the total sales in the dataset?",
        "expected_operation": "sum",
        "expected_column": "Sales",
        "expected_value": 54000
    },
    {
        "question": "Find the highest sales region",
        "expected_operation": "max",
        "expected_column": "Sales",
        "expected_category": "South",
        "expected_value": 18000
    },
    {
        "question": "Find the lowest sales region",
        "expected_operation": "min",
        "expected_column": "Sales",
        "expected_category": "East",
        "expected_value": 9000
    },
    {
        "question": "Calculate the mean sales",
        "expected_operation": "mean",
        "expected_column": "Sales",
        "expected_value": 13500
    },
    {
        "question": "Calculate the sum of profit",
        "expected_operation": "sum",
        "expected_column": "Profit",
        "expected_value": 9300
    },
    {
        "question": "Which region has maximum profit?",
        "expected_operation": "max",
        "expected_column": "Profit",
        "expected_category": "South",
        "expected_value": 3500
    },
    {
        "question": "Which region has minimum profit?",
        "expected_operation": "min",
        "expected_column": "Profit",
        "expected_category": "East",
        "expected_value": 1000
    },

    {
        "question": "Find the maximum Sales",
        "expected_operation": "max",
        "expected_column": "Sales",
        "expected_category": "South",
        "expected_value": 18000
    },
    {
        "question": "Find the minimum Sales",
        "expected_operation": "min",
        "expected_column": "Sales",
        "expected_category": "East",
        "expected_value": 9000
    },
    {
        "question": "Calculate total Sales across all regions",
        "expected_operation": "sum",
        "expected_column": "Sales",
        "expected_value": 54000
    },
    {
        "question": "Calculate total Profit across all regions",
        "expected_operation": "sum",
        "expected_column": "Profit",
        "expected_value": 9300
    },
    {
        "question": "Find the mean Profit",
        "expected_operation": "mean",
        "expected_column": "Profit",
        "expected_value": 2325
    },
    {
        "question": "Find the mean Sales",
        "expected_operation": "mean",
        "expected_column": "Sales",
        "expected_value": 13500
    },
    {
        "question": "Which Region has the highest Profit?",
        "expected_operation": "max",
        "expected_column": "Profit",
        "expected_category": "South",
        "expected_value": 3500
    },
    {
        "question": "Which Region has the lowest Profit?",
        "expected_operation": "min",
        "expected_column": "Profit",
        "expected_category": "East",
        "expected_value": 1000
    },
    {
        "question": "Which Region has the highest Sales?",
        "expected_operation": "max",
        "expected_column": "Sales",
        "expected_category": "South",
        "expected_value": 18000
    },
    {
        "question": "Which Region has the lowest Sales?",
        "expected_operation": "min",
        "expected_column": "Sales",
        "expected_category": "East",
        "expected_value": 9000
    },

    {
        "question": "Tell me the highest sales value",
        "expected_operation": "max",
        "expected_column": "Sales",
        "expected_category": "South",
        "expected_value": 18000
    },
    {
        "question": "Tell me the lowest sales value",
        "expected_operation": "min",
        "expected_column": "Sales",
        "expected_category": "East",
        "expected_value": 9000
    },
    {
        "question": "What is the maximum value of Profit?",
        "expected_operation": "max",
        "expected_column": "Profit",
        "expected_category": "South",
        "expected_value": 3500
    },
    {
        "question": "What is the minimum value of Profit?",
        "expected_operation": "min",
        "expected_column": "Profit",
        "expected_category": "East",
        "expected_value": 1000
    },
    {
        "question": "Give me the average Sales",
        "expected_operation": "mean",
        "expected_column": "Sales",
        "expected_value": 13500
    },
    {
        "question": "Give me the average Profit",
        "expected_operation": "mean",
        "expected_column": "Profit",
        "expected_value": 2325
    },
    {
        "question": "How much Sales were generated in total?",
        "expected_operation": "sum",
        "expected_column": "Sales",
        "expected_value": 54000
    },
    {
        "question": "How much Profit was generated in total?",
        "expected_operation": "sum",
        "expected_column": "Profit",
        "expected_value": 9300
    },
    {
        "question": "Identify the region with the highest Sales",
        "expected_operation": "max",
        "expected_column": "Sales",
        "expected_category": "South",
        "expected_value": 18000
    },
    {
        "question": "Identify the region with the lowest Profit",
        "expected_operation": "min",
        "expected_column": "Profit",
        "expected_category": "East",
        "expected_value": 1000
    },

    {
        "question": "What is the highest sales?",
        "expected_operation": "max",
        "expected_column": "Sales",
        "expected_category": "South",
        "expected_value": 18000
    },
    {
        "question": "What is the lowest profit?",
        "expected_operation": "min",
        "expected_column": "Profit",
        "expected_category": "East",
        "expected_value": 1000
    },
    {
        "question": "Calculate the total amount of Sales",
        "expected_operation": "sum",
        "expected_column": "Sales",
        "expected_value": 54000
    },
    {
        "question": "Calculate the average amount of Profit",
        "expected_operation": "mean",
        "expected_column": "Profit",
        "expected_value": 2325
    },
    {
        "question": "Which region generated maximum profit?",
        "expected_operation": "max",
        "expected_column": "Profit",
        "expected_category": "South",
        "expected_value": 3500
    },
    {
        "question": "Which region generated minimum sales?",
        "expected_operation": "min",
        "expected_column": "Sales",
        "expected_category": "East",
        "expected_value": 9000
    },
    {
        "question": "Find the sum of all profits",
        "expected_operation": "sum",
        "expected_column": "Profit",
        "expected_value": 9300
    },
    {
        "question": "Find the sum of all sales",
        "expected_operation": "sum",
        "expected_column": "Sales",
        "expected_value": 54000
    },
    {
        "question": "Find the mean of all profits",
        "expected_operation": "mean",
        "expected_column": "Profit",
        "expected_value": 2325
    },
    {
        "question": "Find the mean of all sales",
        "expected_operation": "mean",
        "expected_column": "Sales",
        "expected_value": 13500
    },

    {
        "question": "What is the weather today?",
        "expected_operation": "unknown",
        "expected_status": "rejected"
    },
    {
        "question": "Who is the CEO of Google?",
        "expected_operation": "unknown",
        "expected_status": "rejected"
    },
    {
        "question": "Tell me a joke",
        "expected_operation": "unknown",
        "expected_status": "rejected"
    },
    {
        "question": "What is the population of India?",
        "expected_operation": "unknown",
        "expected_status": "rejected"
    },
    {
        "question": "Who invented the computer?",
        "expected_operation": "unknown",
        "expected_status": "rejected"
    }

]
