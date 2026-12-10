# Day 4 – Production Scheduling Optimization

## 1. Problem Definition

A single machine processes three jobs: A, B and C.

| Job | Processing Time (p) | Weight (w) |
|---|---:|---:|
| A | 3 | 2 |
| B | 2 | 5 |
| C | 4 | 1 |

Assumptions:
- All jobs are available at time zero.
- The machine can process only one job at a time.
- Processing is non-preemptive.
- No required idle time.

## 2. Mathematical Model

### Decision Variables

- \(S_j\): Start time of job j.
- \(C_j\): Completion time of job j.
- \(x_{ij}\): Binary variable indicating the relative order of two jobs.

\[
C_j=S_j+p_j
\]

### Objective Function

Minimize total weighted completion time:

\[
\min Z=\sum_{j\in J}w_jC_j
\]

For this example:

\[
\min Z=2C_A+5C_B+C_C
\]

### Non-overlap Constraints

For each job pair (i,j):

\[
S_i+p_i\leq S_j+M(1-x_{ij})
\]

\[
S_j+p_j\leq S_i+Mx_{ij}
\]

Where:

\[
M=\sum_{j\in J}p_j=9
\]

### Variable Bounds

\[
0\leq S_j\leq \sum_{k\in J}p_k-p_j
\]

\[
x_{ij}\in\{0,1\}
\]

## 3. Optimal Schedule

| Job | Start | Completion | Weighted Contribution |
|---|---:|---:|---:|
| B | 0 | 2 | 10 |
| A | 2 | 5 | 10 |
| C | 5 | 9 | 9 |
| **Total** | | | **29** |

Optimal sequence:

\[
B\rightarrow A\rightarrow C
\]

## 4. Python Concepts Learned

- `itertools.combinations()`: Generates unique job pairs.
- Dictionaries: Store processing times and job weights.
- Dictionary comprehension: Creates decision variables for each job.
- `LpBinary`: Defines binary decision variables.
- `lpSum()`: Builds the objective function.
- `lambda`: Defines a small anonymous function.
- `sort(key=...)`: Sorts jobs according to start time.
- `+=`: Accumulates weighted completion contributions.
- `pl.value()`: Retrieves variable values from the optimization model.

## 5. Key Operations Research Concepts

- Single-Machine Scheduling
- Weighted Completion Time
- Mixed-Integer Linear Programming (MILP)
- Binary Decision Variables
- Big-M Formulation
- Non-overlap Constraints
- Optimal Scheduling Sequence

## 6. Business Interpretation

Jobs with higher weights have greater priority in minimizing weighted completion time. The model considers both processing durations and job importance to determine the best production sequence.

This model can be extended to production planning, machine scheduling, warehouse operations and logistics resource allocation.