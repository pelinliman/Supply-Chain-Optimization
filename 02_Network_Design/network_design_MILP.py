
import pulp as pl

# 1. Create the optimization model
model = pl.LpProblem(
    name="Supply_Chain_Network_Design",
    sense=pl.LpMinimize
)

# 2. Define sets
factories = ["F1", "F2"]
warehouses = ["W1", "W2"]
customers = ["C1", "C2", "C3"]

# 3. Input data

factory_capacity = {
    "F1": 100,
    "F2": 150
}

customer_demand = {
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

# 4. Decision variables

# Quantity shipped from factories to warehouses
x = {
    (f, w): model.add_variable(
        name=f"x_{f}_{w}",
        lowBound=0
    )
    for f in factories
    for w in warehouses
}

# Quantity shipped from warehouses to customers
y = {
    (w, c): model.add_variable(
        name=f"y_{w}_{c}",
        lowBound=0
    )
    for w in warehouses
    for c in customers
}

# Binary decision: open the warehouse or not
z = {
    w: model.add_variable(
        name=f"open_{w}",
        cat=pl.LpBinary
    )
    for w in warehouses
}

# 5. Objective function: minimize total cost

transport_cost_1 = pl.lpSum(
    factory_to_warehouse_cost[f, w] * x[f, w]
    for f in factories
    for w in warehouses
)

transport_cost_2 = pl.lpSum(
    warehouse_to_customer_cost[w, c] * y[w, c]
    for w in warehouses
    for c in customers
)

opening_cost = pl.lpSum(
    fixed_cost[w] * z[w]
    for w in warehouses
)

model += (
    transport_cost_1 + transport_cost_2 + opening_cost,
    "Total_Supply_Chain_Cost"
)

# 6. Factory capacity constraints

for f in factories:
    model += (
        pl.lpSum(x[f, w] for w in warehouses)
        <= factory_capacity[f],
        f"Factory_Capacity_{f}"
    )

# 7. Customer demand constraints

for c in customers:
    model += (
        pl.lpSum(y[w, c] for w in warehouses)
        == customer_demand[c],
        f"Customer_Demand_{c}"
    )

# 8. Warehouse flow balance constraints

for w in warehouses:
    model += (
        pl.lpSum(x[f, w] for f in factories)
        ==
        pl.lpSum(y[w, c] for c in customers),
        f"Flow_Balance_{w}"
    )

# 9. Warehouse capacity and opening constraints

for w in warehouses:
    model += (
        pl.lpSum(y[w, c] for c in customers)
        <= warehouse_capacity[w] * z[w],
        f"Warehouse_Capacity_{w}"
    )

# 10. Solve the model

stats = model.solve(
    pl.COIN_CMD(
        msg=True,
        gapRel=0.0
    )
)

# 11. Display results

print("\n--- SUPPLY CHAIN OPTIMIZATION RESULTS ---")
print("Solver Status:", stats.status_str)
print("Minimum Total Cost:", stats.objective)

print("\nWarehouse Decisions:")
for w in warehouses:
    print(w, "Open:", z[w].value())

print("\nFactory to Warehouse Shipments:")
for f in factories:
    for w in warehouses:
        if x[f, w].value() > 0:
            print(f, "->", w, ":", x[f, w].value())

print("\nWarehouse to Customer Shipments:")
for w in warehouses:
    for c in customers:
        if y[w, c].value() > 0:
            print(w, "->", c, ":", y[w, c].value())
