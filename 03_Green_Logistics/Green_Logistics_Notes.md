# Day 3 – Green Logistics & Carbon Emissions Optimization

## 1. Learning Objectives

- Extend a Supply Chain Network Design MILP model with carbon emissions.
- Understand Green Logistics and CO2e.
- Apply the Epsilon-Constraint Method.
- Analyze the trade-off between transportation cost and environmental impact.

## 2. Key Concepts

**Green Logistics:** Planning and managing logistics activities while considering their environmental impact, particularly carbon emissions.

**CO2e (Carbon Dioxide Equivalent):** A common unit used to express the climate impact of different greenhouse gases as an equivalent amount of carbon dioxide.

**Carbon Emission Factor:** The amount of emissions generated per unit transported. In this exercise, emission factors are measured in kg CO2e per unit.

**Epsilon-Constraint Method:** An optimization approach in which one objective is optimized while another performance measure is restricted by a constraint.

In this model:
- Objective: Minimize total supply chain cost.
- Environmental constraint: Total emissions must not exceed 1,200 kg CO2e.

## 3. Mathematical Model

### Decision Variables

- \(x_{fw}\): Quantity shipped from factory \(f\) to warehouse \(w\).
- \(y_{wc}\): Quantity shipped from warehouse \(w\) to customer \(c\).
- \(z_w\): Binary variable indicating whether warehouse \(w\) is open.

### Objective Function

Minimize total cost:

\[
\min Z =
\sum_{f,w} C_{fw}x_{fw}
+\sum_{w,c} C_{wc}y_{wc}
+\sum_w F_wz_w
\]

Where:
- \(C_{fw}\): Factory-to-warehouse transportation cost.
- \(C_{wc}\): Warehouse-to-customer transportation cost.
- \(F_w\): Fixed warehouse opening cost.

### Carbon Emissions Constraint

\[
E =
\sum_{f,w} EF_{fw}x_{fw}
+\sum_{w,c} EG_{wc}y_{wc}
\]

\[
E \leq 1200
\]

Where:
- \(EF_{fw}\): Factory-to-warehouse emission factor.
- \(EG_{wc}\): Warehouse-to-customer emission factor.

The model also includes factory capacity, customer demand, warehouse flow balance, warehouse capacity, warehouse opening and variable-domain constraints.

## 4. Optimization Results

### Solver Results

| Metric | Result |
|---|---:|
| Solver status | Optimal |
| Minimum total cost | 2,370 TL |
| Total emissions | 1,200 kg CO2e |
| Carbon limit | 1,200 kg CO2e |
| Remaining carbon allowance | 0 kg |

### Warehouse Decisions

| Warehouse | Decision |
|---|---|
| W1 | Open |
| W2 | Open |

### Transportation Plan

| Route | Quantity |
|---|---:|
| F1 → W1 | 72 |
| F2 → W2 | 138 |
| W1 → C1 | 72 |
| W2 → C1 | 8 |
| W2 → C2 | 70 |
| W2 → C3 | 60 |

### Cost Breakdown

| Cost Component | Cost |
|---|---:|
| Inbound transportation | 702 TL |
| Outbound transportation | 568 TL |
| Warehouse opening | 1,100 TL |
| **Total** | **2,370 TL** |

### Emissions Breakdown

| Emission Component | Emissions |
|---|---:|
| Inbound transportation | 696 kg |
| Outbound transportation | 504 kg |
| **Total** | **1,200 kg CO2e** |

## 5. Comparison: Day 2 vs. Day 3

| Metric | Day 2: Standard Model | Day 3: Green Model |
|---|---:|---:|
| Total cost | 2,050 TL | 2,370 TL |
| Total emissions | 1,800 kg | 1,200 kg |
| Open warehouses | W2 | W1 and W2 |

- Additional cost: 320 TL (approximately 15.6%).
- Emissions reduction: 600 kg (approximately 33.3%).

The model accepts a higher operating cost to satisfy the environmental target.

This demonstrates the **cost–sustainability trade-off** in supply chain optimization.

## 6. Important Optimization Terms

**Binding Constraint:** A constraint that holds at equality in the optimal solution. The carbon limit is binding because total emissions equal 1,200 kg.

**Feasible Solution:** A solution satisfying all model constraints.

**Optimal Solution:** The best feasible solution according to the objective function.

**Trade-off:** Improving one performance measure may require sacrificing another. Here, reducing emissions increases total cost.

## 7. Python Implementation

The model was implemented using:
- Python
- PuLP 4.3.1
- CBC Solver

The model was solved successfully with the status `Optimal`.

## 8. Key Takeaways

1. Environmental factors can change warehouse location and transportation decisions.
2. The lowest-cost supply chain is not necessarily the most sustainable.
3. Carbon emissions can be incorporated into a MILP model as a constraint.
4. The Epsilon-Constraint Method allows cost minimization under an environmental limit.
5. A binding carbon constraint indicates that the environmental target directly influences the optimal solution.

