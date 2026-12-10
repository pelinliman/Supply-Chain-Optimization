
import pulp as pl

# 1. Create optimization model
model = pl.LpProblem(
    name="Green_Supply_Chain_Optimization",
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

# Factory-to-warehouse transportation costs
factory_to_warehouse_cost = {
    ("F1", "W1"): 4,
    ("F1", "W2"): 6,
    ("F2", "W1"): 5,
    ("F2", "W2"): 3
}

# Warehouse-to-customer distribution costs
warehouse_to_customer_cost = {
    ("W1", "C1"): 3,
    ("W1", "C2"): 5,
    ("W1", "C3"): 4,
    ("W2", "C1"): 4,
    ("W2", "C2"): 2,
    ("W2", "C3"): 3
}

# 4. Carbon emission factors (kg CO2e per unit)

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

# Maximum permitted carbon emissions
carbon_limit = 1200

# 5. Decision variables

# Factory-to-warehouse shipment quantities
x = {
    (f, w): model.add_variable(
        name=f"x_{f}_{w}",
        lowBound=0
    )
    for f in factories
    for w in warehouses
}

# Warehouse-to-customer shipment quantities
y = {
    (w, c): model.add_variable(
        name=f"y_{w}_{c}",
        lowBound=0
    )
    for w in warehouses
    for c in customers
}

# Binary warehouse opening decisions
z = {
    w: model.add_variable(
        name=f"open_{w}",
        cat=pl.LpBinary
    )
    for w in warehouses
}

# 6. Objective function: minimize total cost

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

total_cost = transport_cost_1 + transport_cost_2 + opening_cost

model += total_cost, "Total_Supply_Chain_Cost"

# 7. Carbon emissions calculation

emissions_inbound = pl.lpSum(
    factory_to_warehouse_emission[f, w] * x[f, w]
    for f in factories
    for w in warehouses
)

emissions_outbound = pl.lpSum(
    warehouse_to_customer_emission[w, c] * y[w, c]
    for w in warehouses
    for c in customers
)

total_emissions = emissions_inbound + emissions_outbound

# 8. Factory capacity constraints

for f in factories:
    model += (
        pl.lpSum(x[f, w] for w in warehouses)
        <= factory_capacity[f],
        f"Factory_Capacity_{f}"
    )

# 9. Customer demand constraints

for c in customers:
    model += (
        pl.lpSum(y[w, c] for w in warehouses)
        == customer_demand[c],
        f"Customer_Demand_{c}"
    )

# 10. Warehouse flow balance constraints

for w in warehouses:
    model += (
        pl.lpSum(x[f, w] for f in factories)
        ==
        pl.lpSum(y[w, c] for c in customers),
        f"Flow_Balance_{w}"
    )

# 11. Warehouse capacity and opening constraints

for w in warehouses:
    model += (
        pl.lpSum(y[w, c] for c in customers)
        <= warehouse_capacity[w] * z[w],
        f"Warehouse_Capacity_{w}"
    )

# 12. Carbon emissions constraint

model += (
    total_emissions <= carbon_limit,
    "Carbon_Emissions_Limit"
)

# 13. Solve the model

stats = model.solve(
    pl.COIN_CMD(
        msg=True,
        gapRel=0.0
    )
)

# 14. Display results

print("\n--- GREEN LOGISTICS OPTIMIZATION RESULTS ---")
print("Solver Status:", stats.status_str)
print("Minimum Total Cost:", stats.objective)

print("\nWarehouse Decisions:")
for w in warehouses:
    print(w, "Open:", z[w].value())

print("\nFactory to Warehouse Shipments:")
for f in factories:
    for w in warehouses:
        quantity = x[f, w].value()
        if quantity is not None and quantity > 1e-8:
            print(f, "->", w, ":", quantity)

print("\nWarehouse to Customer Shipments:")
for w in warehouses:
    for c in customers:
        quantity = y[w, c].value()
        if quantity is not None and quantity > 1e-8:
            print(w, "->", c, ":", quantity)

print("\n--- CARBON EMISSIONS REPORT ---")
print("Inbound Emissions:", pl.value(emissions_inbound))
print("Outbound Emissions:", pl.value(emissions_outbound))
print("Total Emissions:", pl.value(total_emissions))
print("Carbon Limit:", carbon_limit)
print("Remaining Carbon Allowance:",
      carbon_limit - pl.value(total_emissions))
