
import pulp as pl
import itertools


# --------------------------------------------------
# 1. SETS - JOBS
# --------------------------------------------------

jobs = ["A", "B", "C"]


# --------------------------------------------------
# 2. PARAMETERS - INPUT DATA
# --------------------------------------------------

processing_time = {
    "A": 3,
    "B": 2,
    "C": 4
}

weight = {
    "A": 2,
    "B": 5,
    "C": 1
}

# Total processing time
total_processing_time = sum(processing_time.values())

# Big-M value
M = total_processing_time


# --------------------------------------------------
# 3. JOB PAIRS
# --------------------------------------------------

pairs = list(itertools.combinations(jobs, 2))


# --------------------------------------------------
# 4. OPTIMIZATION MODEL
# --------------------------------------------------

model = pl.LpProblem(
    name="Production_Scheduling",
    sense=pl.LpMinimize
)


# --------------------------------------------------
# 5. DECISION VARIABLES
# --------------------------------------------------

# Start time of each job
start_time = {
    j: model.add_variable(
        f"Start_{j}",
        lowBound=0,
        upBound=total_processing_time - processing_time[j],
        cat=pl.LpContinuous
    )
    for j in jobs
}

# Binary ordering variables
order = {
    (i, j): model.add_variable(
        f"Order_{i}_{j}",
        cat=pl.LpBinary
    )
    for i, j in pairs
}


# --------------------------------------------------
# 6. OBJECTIVE FUNCTION
# --------------------------------------------------

model += pl.lpSum(
    weight[j] * (
        start_time[j] + processing_time[j]
    )
    for j in jobs
), "Weighted_Completion_Time"


# --------------------------------------------------
# 7. CONSTRAINTS
# --------------------------------------------------

# Non-overlapping constraints
for i, j in pairs:

    model += (
        start_time[i] + processing_time[i]
        <= start_time[j] + M * (1 - order[(i, j)]),
        f"{i}_before_{j}"
    )

    model += (
        start_time[j] + processing_time[j]
        <= start_time[i] + M * order[(i, j)],
        f"{j}_before_{i}"
    )


# --------------------------------------------------
# 8. SOLVE THE MODEL
# --------------------------------------------------

stats = model.solve(
    pl.COIN_CMD(msg=True, gapRel=0.0)
)


# --------------------------------------------------
# 9. DISPLAY RESULTS
# --------------------------------------------------

print("\n--- PRODUCTION SCHEDULING RESULTS ---")

print("Solver Status:", stats.status_str)
print("Minimum Weighted Completion Time:", stats.objective)

if stats.objective is not None:
    schedule = []

    for j in jobs:
        start = pl.value(start_time[j])
        completion = start + processing_time[j]

        schedule.append((j, start, completion, weight[j]))

    schedule.sort(key=lambda item: item[1])

    print("\nOptimal Production Sequence:")

    calculated_objective = 0

    for j, start, completion, w in schedule:
        contribution = w * completion
        calculated_objective += contribution

        print(
            f"Job {j}: "
            f"Start = {start:.0f}, "
            f"Completion = {completion:.0f}, "
            f"Contribution = {contribution:.0f}"
        )

    print("\nRecalculated Objective:", calculated_objective)