
import pandas as pd
from agents.executor import execute_plan

# Create DataFrame with duplicate indexes
df = pd.DataFrame(
    {
        "Region": ["North", "South", "East", "West"],
        "Sales": [12000, 18000, 9000, 15000]
    },
    index=[0, 1, 1, 2]
)

plan = {
    "operation": "max",
    "numeric_column": "Sales",
    "category_column": "Region"
}

result = execute_plan(plan, df)

print("Duplicate Index Test")
print(result)
