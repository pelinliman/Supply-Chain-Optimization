
import pulp as pl

# --------------------------------
# 1. CREATE THE OPTIMIZATION MODEL
# --------------------------------

model = pl.LpProblem(
    name="First_Production_Optimization",
    sense=pl.LpMaximize
)

# --------------------------------
# 2. DEFINE DECISION VARIABLES
# --------------------------------

x = model.add_variable(
    name="Product_X",
    lowBound=0
)

y = model.add_variable(
    name="Product_Y",
    lowBound=0
)

# --------------------------------
# 3. DEFINE OBJECTIVE FUNCTION
# --------------------------------

model += 30 * x + 50 * y, "Total_Profit"

# --------------------------------
# 4. DEFINE CONSTRAINTS
# --------------------------------

model += 2 * x + y <= 100, "Resource_1"
model += x + 2 * y <= 80, "Resource_2"

# --------------------------------
# 5. SOLVE THE MODEL
# --------------------------------

stats = model.solve(pl.COIN_CMD(msg=False))

# --------------------------------
# 6. DISPLAY RESULTS
# --------------------------------

print("\n--- OPTIMIZATION RESULTS ---")

print("Solver Status:", stats.status_str)

print("Product X:", x.value())
print("Product Y:", y.value())

print("Maximum Profit:", stats.objective)


