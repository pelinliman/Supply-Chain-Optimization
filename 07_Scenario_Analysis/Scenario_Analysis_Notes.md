# Scenario Analysis and Sensitivity Analysis

## 1. Project Overview

This module extends the Supply Chain Network Design and Green Logistics optimization models through demand and carbon emission scenario analysis.

The purpose is to evaluate how changes in customer demand and environmental constraints affect:

- Total supply chain cost
- Carbon emissions
- Warehouse opening decisions
- Model feasibility
- Operational decision-making

The analysis uses Mixed-Integer Linear Programming (MILP) and the PuLP optimization library with the CBC solver.

## 2. Business Problem

Supply chain decisions are affected by uncertain demand and environmental regulations.

A distribution network that performs well under current conditions may become costly or infeasible when demand increases or carbon emission limits become stricter.

This analysis investigates the following questions:

1. How does a 10% decrease or increase in customer demand affect total network cost?
2. What happens when the carbon emission limit becomes stricter?
3. Under which combinations of demand and carbon limits does the network become infeasible?
4. How do operational decisions change under different scenarios?

## 3. Model Parameters

### Demand Scenarios

The baseline customer demand is:

| Customer | Baseline Demand |
|---|---:|
| C1 | 80 |
| C2 | 70 |
| C3 | 60 |
| **Total** | **210** |

Three demand scenarios are considered:

| Scenario | Demand Multiplier | Total Demand |
|---|---:|---:|
| Low Demand | 0.90 | 189 |
| Base Demand | 1.00 | 210 |
| High Demand | 1.10 | 231 |

### Carbon Emission Scenarios

Five carbon emission limits are tested:

| Scenario | Carbon Limit |
|---|---:|
| Very Strict | 1,000 kg CO2e |
| Strict | 1,200 kg CO2e |
| Moderate | 1,400 kg CO2e |
| Relaxed | 1,600 kg CO2e |
| Baseline | 1,800 kg CO2e |

A total of 15 scenario combinations are evaluated.

## 4. Mathematical Model

The model minimizes total supply chain cost:

**Total Cost = Inbound Transportation Cost + Outbound Transportation Cost + Warehouse Opening Cost**

Subject to:

- Factory production capacity constraints
- Customer demand satisfaction constraints
- Warehouse flow balance constraints
- Warehouse capacity and opening constraints
- Carbon emission limits

The environmental constraint is:

\[
\text{Total Emissions} \leq \text{Carbon Limit}
\]

The demand parameters are adjusted using the selected demand multiplier.

## 5. Scenario Analysis Results

### Solver Status Summary

| Solver Status | Number of Scenarios |
|---|---:|
| Optimal | 9 |
| GapLimit | 3 |
| Infeasible | 3 |
| **Total** | **15** |

**Important interpretation:**

- `Optimal`: The solver reports an optimal solution.
- `GapLimit`: The solver returned a solution but did not report the normal optimal status. The objective must not be presented as a proven optimum without further verification.
- `Infeasible`: No feasible solution was found under the model constraints.

Twelve scenarios returned an objective value, but only nine were reported as `Optimal`.

### Detailed Results

| Demand | Carbon Limit (kg) | Solver Status | Cost (TL) | Emissions (kg) |
|---:|---:|---|---:|---:|
| 189 | 1,000 | Optimal | 2,287 | 1,000 |
| 189 | 1,200 | Optimal | 2,243 | 1,044 |
| 189 | 1,400 | Optimal | 2,243 | 1,044 |
| 189 | 1,600 | GapLimit | 1,860 | 1,560 |
| 189 | 1,800 | GapLimit | 1,860 | 1,560 |
| 210 | 1,000 | Infeasible | — | — |
| 210 | 1,200 | Optimal | 2,370 | 1,200 |
| 210 | 1,400 | Optimal | 2,370 | 1,160 |
| 210 | 1,600 | Optimal | 2,370 | 1,160 |
| 210 | 1,800 | GapLimit | 2,050 | 1,800 |
| 231 | 1,000 | Infeasible | — | — |
| 231 | 1,200 | Infeasible | — | — |
| 231 | 1,400 | Optimal | 2,497 | 1,276 |
| 231 | 1,600 | Optimal | 2,497 | 1,276 |
| 231 | 1,800 | Optimal | 2,497 | 1,276 |

*Note: GapLimit objective values are reported solver outputs and are not treated as proven optimal values.*

## 6. Key Findings

### Finding 1: Demand Growth Increases Network Cost

At a carbon limit of 1,400 kg CO2e:

| Demand Scenario | Total Cost |
|---|---:|
| Base Demand (210 units) | 2,370 TL |
| High Demand (231 units) | 2,497 TL |

The 10% increase in demand results in an approximately 5.36% increase in total cost.

### Finding 2: Strict Carbon Limits Can Make the Network Infeasible

At baseline demand of 210 units, a carbon limit of 1,000 kg CO2e produces an infeasible model result.

At high demand of 231 units, carbon limits of 1,000 and 1,200 kg CO2e are infeasible.

This demonstrates the interaction between demand requirements, operational capacity, and environmental constraints.

### Finding 3: Cost and Environmental Performance Must Be Evaluated Together

The baseline demand scenario produces the following results:

- At a 1,200 kg carbon limit, the reported cost is 2,370 TL.
- At a 1,400 kg carbon limit, the reported cost remains 2,370 TL, while reported emissions decrease to 1,160 kg.
- At a 1,800 kg carbon limit, the reported objective is 2,050 TL, but the solver status is GapLimit.

The results illustrate the importance of evaluating both cost and environmental performance rather than optimizing either measure in isolation.

## 7. Important Technical Limitations

This analysis is an initial scenario experiment rather than a complete sensitivity analysis.

The following limitations should be considered:

1. Some solver runs returned `GapLimit` instead of `Optimal`.
2. A returned objective value does not independently prove optimality.
3. Solver status and constraint feasibility should be independently validated.
4. The analysis changes demand and carbon limits but does not yet vary transportation costs, facility opening costs, or factory capacities.
5. The results are based on a deterministic optimization model and do not explicitly model demand uncertainty using probability distributions.

Further work will include solver validation, expanded parameter testing, and automated comparison of scenario outcomes.

## 8. Technologies

- Python
- PuLP
- CBC Optimization Solver
- CSV
- Git and GitHub

## 9. Project Files

- `scenario_analysis.py`: Builds and solves the 15 scenario combinations.
- `scenario_sensitivity_results.csv`: Stores the scenario results.

## 10. Conclusion

Scenario analysis provides a practical way to evaluate supply chain decisions under changing demand and environmental requirements.

The results demonstrate that demand growth, carbon restrictions, and operational capacity are interconnected factors affecting supply chain cost and feasibility.

This module extends the initial optimization models from finding a single solution to evaluating alternative operating conditions and supporting more informed managerial decisions.

---

**Author:** Pelin Liman

*Part of the Supply Chain Optimization with Python portfolio project.*