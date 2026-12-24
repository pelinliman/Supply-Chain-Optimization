
# Discrete Event Simulation - M/M/c Queue

## 1. Objective

Develop a Python-based discrete-event simulation of a warehouse loading station using SimPy.

The objective is to evaluate how the number of loading stations affects:
- Server utilization
- Average queue length
- Average number of trucks in the system
- Average waiting time
- Total time in the system

## 2. Model Parameters

| Parameter | Value |
|---|---:|
| Arrival rate | 4 trucks/hour |
| Service rate | 5 trucks/hour/server |
| Server capacity | 1 or 2 |
| Simulation time | 1,500,000 minutes |
| Warm-up period | 75,000 minutes |

## 3. Mathematical Model

The system follows an M/M/c queueing structure.

- Arrivals follow a Poisson process.
- Service times follow an exponential distribution.
- There are c parallel service stations.

Traffic intensity:

rho = lambda / (c * mu)

System stability condition:

lambda < c * mu

Theoretical performance measures are calculated using the Erlang-C formula.

Little's Law:

L = lambda * W

Lq = lambda * Wq

## 4. Simulation Results

### M/M/1

| Metric | Simulation | Theory |
|---|---:|---:|
| Utilization | 0.7989 | 0.8000 |
| Lq | 3.1205 | 3.2000 |
| L | 3.9195 | 4.0000 |
| Wq (minutes) | 46.9460 | 48.0000 |
| W (minutes) | 58.9652 | 60.0000 |

### M/M/2

| Metric | Simulation | Theory |
|---|---:|---:|
| Utilization | 0.3971 | 0.4000 |
| Lq | 0.1475 | 0.1524 |
| L | 0.9418 | 0.9524 |
| Wq (minutes) | 2.2256 | 2.2857 |
| W (minutes) | 14.2092 | 14.2857 |

## 5. Operational Interpretation

Increasing the number of loading stations from one to two reduced simulated average queue waiting time by approximately 95.26%.

The second station significantly improved service performance and reduced congestion.

However, an investment decision requires additional analysis of labor, equipment, energy and operating costs.

## 6. Validation

All reported simulation metrics show less than 3.21% relative error compared with their theoretical values.

The simulation results are consistent with M/M/c queueing theory.

## 7. Technical Stack

- Python
- SimPy
- Mathematical queueing theory
- Erlang-C formula
- Little's Law
