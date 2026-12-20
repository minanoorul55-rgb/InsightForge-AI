
import time
import statistics
import pandas as pd

from evaluation.test_questions import test_questions
from single_agent import analyze_question
from agents.planner import create_plan
from agents.coder import generate_code
from agents.reviewer import review_code
from agents.executor import execute_plan


# Sample dataset
df = pd.DataFrame({
    "Region": ["North", "South", "East", "West"],
    "Sales": [12000, 18000, 9000, 15000],
    "Profit": [2000, 3500, 1000, 2800]
})

numeric_columns = df.select_dtypes(include="number").columns.tolist()
categorical_columns = df.select_dtypes(
    include=["object", "category", "str"]
).columns.tolist()


def run_single_agent():
    for test in test_questions:
        analyze_question(test["question"], df)


def run_multi_agent():
    for test in test_questions:
        plan = create_plan(
            test["question"],
            numeric_columns,
            categorical_columns
        )

        generated_code = generate_code(plan)

        review_result = review_code(
            plan,
            generated_code,
            df.columns.tolist()
        )

        if review_result["approved"]:
            execute_plan(plan, df)


# Warm-up runs
for _ in range(3):
    run_single_agent()
    run_multi_agent()


# Benchmark
ROUNDS = 20

single_times = []
multi_times = []

for round_number in range(ROUNDS):

    if round_number % 2 == 0:
        start = time.perf_counter()
        run_single_agent()
        single_times.append(time.perf_counter() - start)

        start = time.perf_counter()
        run_multi_agent()
        multi_times.append(time.perf_counter() - start)

    else:
        start = time.perf_counter()
        run_multi_agent()
        multi_times.append(time.perf_counter() - start)

        start = time.perf_counter()
        run_single_agent()
        single_times.append(time.perf_counter() - start)


# Statistics
single_mean = statistics.mean(single_times)
multi_mean = statistics.mean(multi_times)

single_median = statistics.median(single_times)
multi_median = statistics.median(multi_times)


# Results
print("\n===== FINAL PERFORMANCE BENCHMARK =====")

print("Total Test Cases:", len(test_questions))
print("Warm-up Runs: 3")
print("Benchmark Rounds:", ROUNDS)

print("\n===== SINGLE-AGENT =====")
print(f"Mean Time: {single_mean:.6f} seconds")
print(f"Median Time: {single_median:.6f} seconds")

print("\n===== MULTI-AGENT =====")
print(f"Mean Time: {multi_mean:.6f} seconds")
print(f"Median Time: {multi_median:.6f} seconds")

print("\n===== PERFORMANCE COMPARISON =====")

if multi_mean < single_mean:
    print("Faster System: Multi-Agent")
else:
    print("Faster System: Single-Agent")

print(
    f"Mean Time Difference: "
    f"{abs(single_mean - multi_mean):.6f} seconds"
)
