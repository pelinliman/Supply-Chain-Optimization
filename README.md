# Supply Chain Optimization with Python

A practical portfolio project focused on mathematical optimization and operational decision-making in supply chain management and logistics.

The project demonstrates how Python and **PuLP** can be used to formulate and solve optimization problems, evaluate operational constraints, and support cost-efficient and sustainable supply chain decisions.

## Project Modules

### 1. Linear Programming
- Product mix optimization
- Profit maximization
- Resource capacity constraints

### 2. Supply Chain Network Design
- Mixed-Integer Linear Programming (MILP)
- Warehouse location decisions
- Factory-to-warehouse and warehouse-to-customer transportation
- Fixed and variable cost minimization

### 3. Green Logistics Optimization
- Carbon emission constraints
- Cost and environmental impact trade-offs
- Sustainable distribution network decisions

### 4. Production Scheduling
- Single-machine scheduling
- Binary decision variables
- Big-M formulation
- Minimization of weighted completion time

## Technologies

- Python
- PuLP
- CBC Optimization Solver
- Git and GitHub

## Installation

Clone the repository:

```bash
git clone https://github.com/pelinliman/Supply-Chain-Optimization.git
cd Supply-Chain-Optimization
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required packages:

```bash
pip install -r requirements.txt
```

## Running the Models

Run each optimization model from the project root:

```bash
python 01_Linear_Programming/first_lp_model.py
python 02_Network_Design/network_design_MILP.py
python 03_Green_Logistics/green_logistics_MILP.py
python 04_Scheduling/job_shop_scheduling.py
```

## Learning Objectives

- Translate operational problems into mathematical optimization models.
- Understand decision variables, objective functions, and constraints.
- Apply Linear Programming (LP) and Mixed-Integer Linear Programming (MILP).
- Use Python to solve supply chain and logistics problems.
- Evaluate trade-offs between cost, capacity, scheduling, and sustainability.

---

**Author:** [pelinliman](https://github.com/pelinliman)