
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
 ---

# Discrete Event Simulation - Production Line and Material Flow

## 8. Objective

Develop a Python-based discrete-event simulation of a multi-stage production line using SimPy.

The objective is to evaluate how material flows through sequential production stations and identify operational bottlenecks.

The model evaluates:
- Average waiting time at each station
- Resource utilization
- Production throughput
- Total flow time
- Bottleneck identification

## 9. Model Structure

The production line consists of four sequential stations:

1. Production
2. Quality Control
3. Packaging
4. Shipment

Each product must complete all four processing stages before leaving the system.

Each station has one available resource. If a resource is occupied, arriving products wait in its queue.

## 10. Model Parameters

| Parameter | Value |
|---|---:|
| Arrival rate | 6 products/hour |
| Production service rate | 10 products/hour |
| Quality Control service rate | 7 products/hour |
| Packaging service rate | 9 products/hour |
| Shipment service rate | 12 products/hour |
| Server capacity per station | 1 |
| Simulation time | 10,000 minutes |
| Warm-up period | 500 minutes |

Service times follow exponential distributions.

## 11. Mathematical Model

The theoretical utilization of each station is calculated as:

rho_i = lambda / mu_i

Where:

- lambda = Product arrival rate (products/hour)
- mu_i = Service rate of station i (products/hour)
- rho_i = Theoretical utilization of station i

The system's theoretical utilization values are:

| Station | Calculation | Theoretical Utilization |
|---|---:|---:|
| Production | 6 / 10 | 60.00% |
| Quality Control | 6 / 7 | 85.71% |
| Packaging | 6 / 9 | 66.67% |
| Shipment | 6 / 12 | 50.00% |

Throughput:

Throughput = Completed Products / Observation Time

Total flow time:

Flow Time = Completion Time - Arrival Time

## 12. Simulation Results

| Station | Average Waiting Time (min) | Simulated Utilization | Theoretical Utilization |
|---|---:|---:|---:|
| Production | 10.2932 | 63.9517% | 60.0000% |
| Quality Control | 61.8475 | 89.3905% | 85.7143% |
| Packaging | 12.6685 | 67.1346% | 66.6667% |
| Shipment | 6.0257 | 54.8748% | 50.0000% |

### Overall System Performance

| Metric | Result |
|---|---:|
| Completed products | 998 |
| Throughput | 6.3032 products/hour |
| Average total flow time | 117.3256 minutes |
| Identified bottleneck | Quality Control |

## 13. Bottleneck Analysis

Quality Control was identified as the production line's bottleneck.

It had:
- The highest theoretical utilization (85.71%).
- The highest simulated utilization (89.39%).
- The longest average waiting time (61.85 minutes).

The results indicate that the Quality Control station has limited spare capacity relative to the incoming product flow.

High utilization increases the risk of queue accumulation, particularly when service times and arrivals are stochastic.

## 14. Capacity Improvement Analysis

Two possible capacity improvement decisions were considered:

- Increasing Production capacity from 10 to 15 products/hour.
- Increasing Quality Control capacity from 7 to 10 products/hour.

Increasing Quality Control capacity directly addresses the identified bottleneck.

Its theoretical utilization would decrease from:

rho_QC = 6 / 7 = 85.71%

to:

rho_QC = 6 / 10 = 60.00%

This is expected to reduce congestion and waiting time at the Quality Control station.

The impact on the entire production line should ultimately be verified through simulation.

## 15. Operational Interpretation

The simulation demonstrates that production line performance depends not only on individual station capacities but also on the interaction between sequential processes.

Quality Control represents the main source of congestion in the modeled system.

Increasing capacity at a non-bottleneck station may not directly resolve the system's primary waiting-time problem.

Therefore, bottleneck identification is essential before making production capacity improvement decisions.

## 16. Technical Stack

- Python
- SimPy
- Discrete Event Simulation
- Production Line Modeling
- Material Flow Analysis
- Bottleneck Analysis
- Throughput and Resource Utilization Analysis
  
# Day 3 – Stochastic Disruptions in Supply Chains

## 17. Machine Breakdown Simulation

### Objective
To model random machine failures and repair times using Python and SimPy, and evaluate the impact of equipment breakdowns on operational availability.

### Model Parameters

| Parameter | Value | Unit |
|---|---:|---|
| MTBF | 480 | minutes |
| MTTR | 60 | minutes |
| Simulation horizon | 10,000 | minutes |
| Random seed | 42 | - |

### Key Concepts

- **MTBF (Mean Time Between Failures):** Average operating time between consecutive machine failures.
- **MTTR (Mean Time To Repair):** Average time required to repair a failed machine.
- **Availability:** Proportion of total time during which the machine is operational.

Theoretical availability:

\[
A=\frac{MTBF}{MTBF+MTTR}
\]

\[
A=\frac{480}{480+60}=0.8889=88.89\%
\]

Both operating time and repair time are included in the total cycle because the machine is operational during MTBF and unavailable during MTTR.

### Simulation Results

| Metric | Simulated Result |
|---|---:|
| Failure count | 18 |
| Operating time | 9,002.17 min |
| Downtime | 760.18 min |
| Simulated availability | 92.21% |
| Theoretical availability | 88.89% |

The simulated availability differs from the theoretical value because the simulation uses random failure and repair durations over a finite time horizon.

**Measurement limitation:** The initial implementation did not account for the entire simulation horizon in its operating-time and downtime totals. Therefore, the simulated availability is an approximate result and should not be treated as a fully reconciled time-accounting measure.

### Machine Comparison

Two machines were compared:

| Parameter | Machine A | Machine B |
|---|---:|---:|
| MTBF | 480 min | 600 min |
| MTTR | 60 min | 120 min |
| Theoretical availability | 88.89% | 83.33% |

Machine A has higher theoretical availability despite having a lower MTBF, because its repair time is substantially shorter.

---

## 18. Supplier Delay Simulation

### Objective
To evaluate how stochastic supplier delays affect raw material availability and production continuity.

### Model Parameters

| Parameter | Value | Unit |
|---|---:|---|
| Initial stock coverage | 3 | days |
| Planned delivery time | 2 | days |
| Average supplier delay | 0.5 | days |
| Simulation horizon | 90 | days |
| Random seed | 42 | - |

### Mathematical Model

Supplier delay is represented by an exponential distribution:

\[
T_{delay}\sim Exp(\lambda)
\]

\[
\lambda=\frac{1}{0.5}=2
\]

Total delivery lead time:

\[
T_{delivery}=T_{planned}+T_{delay}
\]

Stockout duration per delivery cycle:

\[
T_{stockout}=\max(0,T_{delivery}-T_{stock})
\]

Production continues while raw material inventory is available. If delivery arrives after the initial stock is exhausted, production stops until the delivery arrives.

### Simulation Results

| Metric | Result |
|---|---:|
| Simulation horizon | 90 days |
| Completed deliveries | 36 |
| Stockout events | 3 |
| Production operating time | 88.50 days |
| Production downtime | 1.50 days |
| Production operating rate | 98.34% |
| Downtime rate | 1.66% |
| Average delay of counted deliveries | 0.44 days |

### Time Validation

The final simulation accounts for the complete 90-day horizon:

\[
T_{operating}+T_{downtime}=90
\]

\[
88.50+1.50=90.00\text{ days}
\]

The time-accounting validation was successful.

### Interpretation

- The initial three-day inventory buffer protected production against many supplier delays.
- Three stockout events occurred when delivery lead time exceeded available stock coverage.
- Total production downtime was 1.50 days over the 90-day simulation horizon.
- Inventory buffers can reduce the operational impact of supplier uncertainty, but they do not eliminate stockout risk.

### Model Limitations

This is a simplified supplier-delay model. It assumes that each delivery cycle starts with three days of inventory coverage. It does not explicitly model purchase quantities, variable demand, safety-stock policies, reorder points, or multiple suppliers.

The average delay of 0.44 days refers to the random delay component of counted deliveries, not total delivery lead time.

---

## 19. Day 3 – Technical Summary

The third day focused on stochastic disruptions in supply chain operations.

Two discrete-event simulation applications were developed:

1. Machine breakdown simulation using MTBF, MTTR, and availability.
2. Supplier delay simulation using exponential random delays and inventory coverage.

These models demonstrate how equipment reliability and supplier uncertainty can affect production continuity, resource availability, and operational performance.

### Technical Stack

- Python
- SimPy
- Random number generation
- Exponential probability distribution
- Discrete-event simulation
- Availability and downtime analysis
- Inventory coverage and stockout analysis

### Technical Impact Statement

Developed stochastic discrete-event simulation models using Python and SimPy to evaluate machine reliability and supplier delivery uncertainty. Applied MTBF, MTTR, availability analysis, and exponential probability distributions to quantify equipment downtime and material-related production interruptions. Validated a 90-day supplier-delay simulation with complete time accounting, identifying three stockout events and 1.50 days of production downtime.
