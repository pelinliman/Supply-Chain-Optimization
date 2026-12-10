
# Supply Chain Network Design – MILP Model

## 1. Project Objective

The objective is to design a cost-efficient supply chain network.

The company needs to decide:
- Which warehouses should be opened?
- How much should each factory ship to each warehouse?
- How much should each warehouse distribute to each customer?

The objective is to minimize total supply chain costs while satisfying all operational constraints.

## 2. Network Structure

- 2 Factories: F1, F2
- 2 Warehouses: W1, W2
- 3 Customers: C1, C2, C3

## 3. Input Data

### Factory Capacities

| Factory | Capacity |
|---|---:|
| F1 | 100 |
| F2 | 150 |

### Customer Demand

| Customer | Demand |
|---|---:|
| C1 | 80 |
| C2 | 70 |
| C3 | 60 |

Total demand = 210 units.

### Warehouse Capacities and Fixed Costs

| Warehouse | Capacity | Fixed Cost |
|---|---:|---:|
| W1 | 120 | 500 |
| W2 | 220 | 600 |

### Factory-to-Warehouse Transportation Costs

| | W1 | W2 |
|---|---:|---:|
| F1 | 4 | 6 |
| F2 | 5 | 3 |

### Warehouse-to-Customer Distribution Costs

| | C1 | C2 | C3 |
|---|---:|---:|---:|
| W1 | 3 | 5 | 4 |
| W2 | 4 | 2 | 3 |

## 4. Decision Variables

x_fw = Quantity shipped from factory f to warehouse w.

y_wc = Quantity shipped from warehouse w to customer c.

z_w = Binary warehouse opening decision.

- z_w = 1: Warehouse is open.
- z_w = 0: Warehouse is closed.

## 5. Objective Function

Minimize total cost:

Z =
Factory-to-warehouse transportation cost
+ Warehouse-to-customer distribution cost
+ Fixed warehouse opening cost

Mathematical formulation:

Min Z = Σ C_fw * x_fw
      + Σ D_wc * y_wc
      + Σ F_w * z_w

## 6. Constraints

### Factory Capacity

Σ x_fw <= Factory Capacity_f

### Customer Demand

Σ y_wc = Customer Demand_c

### Warehouse Flow Balance

Σ x_fw = Σ y_wc

### Warehouse Capacity and Opening

Σ y_wc <= Warehouse Capacity_w * z_w

### Variable Domains

x_fw >= 0
y_wc >= 0
z_w ∈ {0,1}

## 7. Optimization Results

Solver: CBC

Solver log: Optimal solution found
Optimality gap: 0

Minimum Total Cost = 2,050 TL

### Warehouse Decisions

| Warehouse | Decision |
|---|---|
| W1 | Closed |
| W2 | Open |

### Factory-to-Warehouse Shipments

| Route | Quantity |
|---|---:|
| F1 -> W2 | 60 |
| F2 -> W2 | 150 |

### Warehouse-to-Customer Shipments

| Route | Quantity |
|---|---:|
| W2 -> C1 | 80 |
| W2 -> C2 | 70 |
| W2 -> C3 | 60 |

## 8. Cost Breakdown

| Cost Component | Cost |
|---|---:|
| Factory-to-Warehouse | 810 TL |
| Warehouse-to-Customer | 640 TL |
| Warehouse Opening | 600 TL |
| Total | 2,050 TL |

## 9. Key Concepts

- Mixed Integer Linear Programming (MILP)
- Binary Decision Variables
- Supply Chain Network Design
- Fixed Opening Cost
- Transportation Cost
- Distribution Cost
- Flow Balance
- Capacity Constraints
- Customer Demand
- Optimal Solution

## 10. Business Interpretation

The model selects Warehouse 2 as the only operating warehouse.

Its capacity of 220 units is sufficient to satisfy total customer demand of 210 units.

Opening Warehouse 1 would introduce an additional fixed cost without being necessary for satisfying demand.

The resulting network has a minimum total cost of 2,050 TL.
