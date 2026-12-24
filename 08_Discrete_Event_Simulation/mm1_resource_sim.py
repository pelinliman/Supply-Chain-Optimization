

"""
Discrete Event Simulation - M/M/c Queue

Warehouse loading station simulation.

Run from project root:
python 08_Discrete_Event_Simulation/mm1_resource_sim.py
"""

import random
import simpy

from simulation_metrics import (
    calculate_theoretical_metrics,
    calculate_simulation_metrics,
    calculate_relative_error
)


# --------------------------------------------------
# 1. PARAMETERS
# --------------------------------------------------

ARRIVAL_RATE = 4
SERVICE_RATE = 5

SERVER_CAPACITY = 2

SIMULATION_TIME = 1_500_000
WARMUP_TIME = 75_000

RANDOM_SEED = 42


# --------------------------------------------------
# 2. STATISTICS
# --------------------------------------------------

waiting_times = []
system_times = []
busy_intervals = []


# --------------------------------------------------
# 3. TRUCK PROCESS
# --------------------------------------------------

def truck_process(env, truck_id, station, arrival_time):

    with station.request() as request:

        yield request

        service_start = env.now

        waiting_time = service_start - arrival_time

        service_time = random.expovariate(
            SERVICE_RATE / 60
        )

        service_end = service_start + service_time

        busy_intervals.append(
            (service_start, service_end)
        )

        yield env.timeout(service_time)

        if arrival_time >= WARMUP_TIME:

            waiting_times.append(waiting_time)

            system_times.append(
                env.now - arrival_time
            )


# --------------------------------------------------
# 4. ARRIVAL GENERATOR
# --------------------------------------------------

def arrival_generator(env, station):

    truck_id = 0

    while env.now < SIMULATION_TIME:

        interarrival_time = random.expovariate(
            ARRIVAL_RATE / 60
        )

        yield env.timeout(interarrival_time)

        if env.now >= SIMULATION_TIME:
            break

        truck_id += 1

        arrival_time = env.now

        env.process(
            truck_process(
                env,
                truck_id,
                station,
                arrival_time
            )
        )


# --------------------------------------------------
# 5. MAIN SIMULATION
# --------------------------------------------------

def main():

    random.seed(RANDOM_SEED)

    env = simpy.Environment()

    station = simpy.Resource(
        env,
        capacity=SERVER_CAPACITY
    )

    env.process(
        arrival_generator(env, station)
    )

    # Drain all customers after arrival generation ends
    env.run()

    simulated = calculate_simulation_metrics(
        waiting_times=waiting_times,
        system_times=system_times,
        busy_intervals=busy_intervals,
        warmup_time=WARMUP_TIME,
        simulation_time=SIMULATION_TIME,
        server_capacity=SERVER_CAPACITY
    )

    theoretical = calculate_theoretical_metrics(
        arrival_rate=ARRIVAL_RATE,
        service_rate=SERVICE_RATE,
        server_capacity=SERVER_CAPACITY
    )

    print(
        f"\n========== M/M/{SERVER_CAPACITY} SIMULATION =========="
    )

    print(f"Arrival rate: {ARRIVAL_RATE} trucks/hour")
    print(f"Service rate: {SERVICE_RATE} trucks/hour")
    print(f"Server capacity: {SERVER_CAPACITY}")

    print("\n--- SIMULATION RESULTS ---")

    for key, value in simulated.items():
        print(f"{key}: {value:.4f}")

    print("\n--- THEORETICAL RESULTS ---")

    for key, value in theoretical.items():
        print(f"{key}: {value:.4f}")

    print("\n--- RELATIVE ERRORS ---")

    metric_pairs = [
        ("utilization", "utilization"),
        ("Lq", "Lq"),
        ("L", "L"),
        ("Wq_minutes", "Wq_minutes"),
        ("W_minutes", "W_minutes")
    ]

    for sim_key, theory_key in metric_pairs:

        error = calculate_relative_error(
            simulated[sim_key],
            theoretical[theory_key]
        )

        print(f"{sim_key}: {error:.2f}%")

    print("\n======================================")


if __name__ == "__main__":
    main()
