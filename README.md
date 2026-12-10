# Supply Chain Optimization with Python

A practical operations research project applying mathematical optimization to supply chain management, logistics, and production planning.

This repository demonstrates how Python and mathematical programming can support operational decision-making through cost minimization, profit maximization, resource allocation, network design, sustainability, and scheduling.

## Project Overview

The project currently contains four optimization models:

| Module | Optimization Problem | Main Objective |
|---|---|---|
| 01 – Linear Programming | Product Mix | Maximize total profit |
| 02 – Network Design | Supply Chain Network Design (MILP) | Minimize total distribution cost |
| 03 – Green Logistics | Sustainable Network Design (MILP) | Minimize cost under an emissions limit |
| 04 – Scheduling | Single-Machine Scheduling | Minimize weighted completion time |
| 05 – Results Reporting | CSV-Based Results Export | Export optimization results into structured datasets |
| 06 – Data Visualization | Optimization Results Visualization | Visualize production, network flows, costs, and emissions |
| 07 – Scenario Analysis | Demand and Carbon Limit Scenarios | Evaluate cost, emissions, and feasibility |

## 1. Linear Programming – Product Mix Optimization

**Business problem:** Determine the optimal production quantities of two products when production resources are limited.

**Model characteristics:**
- Linear Programming (LP)
- Profit maximization
- Resource capacity constraints
- Continuous decision variables

**Objective:** Maximize total production profit while respecting resource availability.

**Result:** The model produces 40 units of Product X and 20 units of Product Y, achieving a maximum profit of 2,200 TL.

## 2. Supply Chain Network Design

**Business problem:** Decide which warehouses to open and how much product to transport from factories to warehouses and then to customers.

**Model characteristics:**
- Mixed-Integer Linear Programming (MILP)
- Warehouse opening decisions
- Factory and warehouse capacity constraints
- Customer demand satisfaction
- Fixed facility-opening and transportation costs

**Objective:** Minimize total supply chain network cost.

**Result:** The model selects Warehouse W2 as the distribution facility and achieves a total cost of 2,050 TL.

## 3. Green Logistics Optimization

**Business problem:** Redesign the distribution network to reduce transportation-related carbon emissions while satisfying customer demand and operational constraints.

**Model characteristics:**
- Mixed-Integer Linear Programming (MILP)
- Carbon emission constraints
- Warehouse location decisions
- Transportation cost optimization
- Cost and environmental impact trade-offs

**Objective:** Minimize total network cost subject to a carbon emissions limit.

**Result:** The optimized network achieves a total cost of 2,370 TL and total emissions of 1,200 kg.

Compared with the standard network design model:
- Total cost increases by 320 TL (approximately 15.6%).
- Carbon emissions decrease by 600 kg (approximately 33.3%).

## 4. Production Scheduling – Single-Machine Scheduling

**Business problem:** Determine the processing sequence of jobs on a single machine to minimize weighted completion time.

**Model characteristics:**
- Mixed-Integer Linear Programming (MILP)
- Binary sequencing variables
- Big-M formulation
- Non-preemptive job processing

**Objective:** Minimize the sum of weighted job completion times.

**Result:** The schedule is B → A → C, with a calculated weighted completion-time objective of 29.

## Technologies and Tools

- Python 3.13
- PuLP 4.3.1
- CBC Optimization Solver
- Git
- GitHub
- Visual Studio Code

## Repository Structure

```text
Supply_Chain_Optimization/
│
├── 01_Linear_Programming/
│   ├── first_lp_model.py
│   └── LP_Model_Notes.md
│
├── 02_Network_Design/
│   ├── network_design_MILP.py
│   └── Network_Design_Notes.md
│
├── 03_Green_Logistics/
│   ├── green_logistics_MILP.py
│   └── Green_Logistics_Notes.md
│
├── 04_Scheduling/
│   ├── job_shop_scheduling.py
│   └── Scheduling_Notes.md

├── 05_Results_Reporting/
│   └── export_results.py

├── 06_Data_Visualization/
│   └── visualize_results.py

│├── 07_Scenario_Analysis/
│   ├── scenario_analysis.py
│   └── Scenario_Analysis_Notes.md

├── .gitignore
├── README.md
└── requirements.txt
```

## Installation

Clone the repository:

```bash
git clone https://github.com/pelinliman/Supply-Chain-Optimization.git
cd Supply-Chain-Optimization
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Models

Run each model from the project root directory:

```bash
python 01_Linear_Programming/first_lp_model.py
python 02_Network_Design/network_design_MILP.py
python 03_Green_Logistics/green_logistics_MILP.py
python 04_Scheduling/job_shop_scheduling.py
```

## Learning Objectives

Through this project, I am developing practical skills in:

- Mathematical optimization and operations research
- Linear Programming (LP) and Mixed-Integer Linear Programming (MILP)
- Supply chain network design
- Production planning and scheduling
- Logistics cost and capacity analysis
- Sustainable supply chain decision-making
- Python-based optimization modeling

## Author

**Pelin Liman**

[GitHub Profile](https://github.com/pelinliman)

---

*This is an evolving learning and portfolio project. Additional optimization models, computational experiments, and visual analyses will be added as the project develops.*