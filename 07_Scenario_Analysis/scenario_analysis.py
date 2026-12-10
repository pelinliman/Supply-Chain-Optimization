
import csv
from pathlib import Path

import pulp as pl


# ==================================================
# 1. PROJECT PATHS
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

OUTPUT_DIR = PROJECT_ROOT / "results" / "tables"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ==================================================
# 2. BASE MODEL DATA
# ==================================================

factories = ["F1", "F2"]
warehouses = ["W1", "W2"]
customers = ["C1", "C2", "C3"]

factory_capacity = {
    "F1": 100,
    "F2": 150
}

base_demand = {
    "C1": 80,
    "C2": 70,
    "C3": 60
}

warehouse_capacity = {
    "W1": 120,
    "W2": 220
}

fixed_cost = {
    "W1": 500,
    "W2": 600
}

factory_to_warehouse_cost = {
    ("F1", "W1"): 4,
    ("F1", "W2"): 6,
    ("F2", "W1"): 5,
    ("F2", "W2"): 3
}

warehouse_to_customer_cost = {
    ("W1", "C1"): 3,
    ("W1", "C2"): 5,
    ("W1", "C3"): 4,
    ("W2", "C1"): 4,
    ("W2", "C2"): 2,
    ("W2", "C3"): 3
}

factory_to_warehouse_emission = {
    ("F1", "W1"): 2,
    ("F1", "W2"): 8,
    ("F2", "W1"): 5,
    ("F2", "W2"): 4
}

warehouse_to_customer_emission = {
    ("W1", "C1"): 2,
    ("W1", "C2"): 4,
    ("W1", "C3"): 3,
    ("W2", "C1"): 5,
    ("W2", "C2"): 2,
    ("W2", "C3"): 3
}


# ==================================================
# 3. SCENARIO PARAMETERS
# ==================================================

demand_multipliers = [0.90, 1.00, 1.10]

carbon_limits = [
    1000,
    1200,
    1400,
    1600,
    1800
]


# ==================================================
# 4. OPTIMIZATION FUNCTION
# ==================================================

def solve_scenario(demand_multiplier, carbon_limit):

    demand = {
        customer: base_demand[customer] * demand_multiplier
        for customer in customers
    }

    model = pl.LpProblem(
        name="Supply_Chain_Scenario_Analysis",
        sense=pl.LpMinimize
    )

    # Decision variables
    x = {
        (f, w): model.add_variable(
            name=f"x_{f}_{w}",
            lowBound=0
        )
        for f in factories
        for w in warehouses
    }

    y = {
        (w, c): model.add_variable(
            name=f"y_{w}_{c}",
            lowBound=0
        )
        for w in warehouses
        for c in customers
    }

    z = {
        w: model.add_variable(
            name=f"open_{w}",
            cat=pl.LpBinary
        )
        for w in warehouses
    }

    # Objective function
    inbound_cost = pl.lpSum(
        factory_to_warehouse_cost[f, w] * x[f, w]
        for f in factories
        for w in warehouses
    )

    outbound_cost = pl.lpSum(
        warehouse_to_customer_cost[w, c] * y[w, c]
        for w in warehouses
        for c in customers
    )

    opening_cost = pl.lpSum(
        fixed_cost[w] * z[w]
        for w in warehouses
    )

    model += (
        inbound_cost + outbound_cost + opening_cost,
        "Total_Cost"
    )

    # Factory capacity
    for f in factories:
        model += (
            pl.lpSum(x[f, w] for w in warehouses)
            <= factory_capacity[f],
            f"Factory_Capacity_{f}"
        )

    # Customer demand
    for c in customers:
        model += (
            pl.lpSum(y[w, c] for w in warehouses)
            == demand[c],
            f"Customer_Demand_{c}"
        )

    # Warehouse flow balance
    for w in warehouses:
        model += (
            pl.lpSum(x[f, w] for f in factories)
            ==
            pl.lpSum(y[w, c] for c in customers),
            f"Flow_Balance_{w}"
        )

    # Warehouse capacity and opening decisions
    for w in warehouses:
        model += (
            pl.lpSum(y[w, c] for c in customers)
            <= warehouse_capacity[w] * z[w],
            f"Warehouse_Capacity_{w}"
        )

    # Carbon emissions
    inbound_emissions = pl.lpSum(
        factory_to_warehouse_emission[f, w] * x[f, w]
        for f in factories
        for w in warehouses
    )

    outbound_emissions = pl.lpSum(
        warehouse_to_customer_emission[w, c] * y[w, c]
        for w in warehouses
        for c in customers
    )

    total_emissions = inbound_emissions + outbound_emissions

    model += (
        total_emissions <= carbon_limit,
        "Carbon_Limit"
    )

    # Solve
    stats = model.solve(
        pl.COIN_CMD(msg=False, gapRel=0.0)
    )

    status = stats.status_str

    # Prepare result
    result = {
        "demand_multiplier": demand_multiplier,
        "total_demand": sum(demand.values()),
        "carbon_limit_kg": carbon_limit,
        "solver_status": status,
        "total_cost_TL": "",
        "actual_emissions_kg": "",
        "remaining_carbon_allowance_kg": "",
        "open_warehouses": ""
    }

    if stats.objective is not None:

        actual_emissions = pl.value(total_emissions)

        opened = [
            w for w in warehouses
            if z[w].value() is not None and z[w].value() > 0.5
        ]

        result["total_cost_TL"] = round(stats.objective, 2)
        result["actual_emissions_kg"] = round(actual_emissions, 2)

        result["remaining_carbon_allowance_kg"] = round(
            carbon_limit - actual_emissions,
            2
        )

        result["open_warehouses"] = ", ".join(opened)

    return result


# ==================================================
# 5. RUN ALL SCENARIOS
# ==================================================

results = []

for demand_multiplier in demand_multipliers:

    for carbon_limit in carbon_limits:

        result = solve_scenario(
            demand_multiplier,
            carbon_limit
        )

        results.append(result)

        print(
            f"Demand: {demand_multiplier:.0%} | "
            f"Carbon Limit: {carbon_limit} kg | "
            f"Status: {result['solver_status']}"
        )


# ==================================================
# 6. EXPORT RESULTS TO CSV
# ==================================================

output_file = OUTPUT_DIR / "scenario_sensitivity_results.csv"

headers = [
    "demand_multiplier",
    "total_demand",
    "carbon_limit_kg",
    "solver_status",
    "total_cost_TL",
    "actual_emissions_kg",
    "remaining_carbon_allowance_kg",
    "open_warehouses"
]

with open(
    output_file,
    mode="w",
    newline="",
    encoding="utf-8-sig"
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=headers
    )

    writer.writeheader()
    writer.writerows(results)


# ==================================================
# 7. FINAL SUMMARY
# ==================================================

feasible_count = sum(
    1 for row in results
    if row["total_cost_TL"] != ""
)

infeasible_count = len(results) - feasible_count

print("\n========== SCENARIO ANALYSIS SUMMARY ==========")
print("Total Scenarios:", len(results))
print("Scenarios with a returned objective:", feasible_count)
print("Scenarios without an objective:", infeasible_count)
print("Results saved to:", output_file)
print("================================================")

