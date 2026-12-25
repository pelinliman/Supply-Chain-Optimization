
"""
Machine Breakdown Simulation

Models stochastic machine failures and repairs
using SimPy.

Run from project root:
python 08_Discrete_Event_Simulation/machine_breakdown_sim.py
"""

import random
import simpy


# --------------------------------------------------
# 1. PARAMETERS
# --------------------------------------------------

MTBF = 480  # minutes
MTTR = 60   # minutes

SIMULATION_TIME = 10_000
RANDOM_SEED = 42


# --------------------------------------------------
# 2. STATISTICS
# --------------------------------------------------

operating_time = 0
downtime = 0
failure_count = 0


# --------------------------------------------------
# 3. MACHINE PROCESS
# --------------------------------------------------

def machine_process(env):

    global operating_time
    global downtime
    global failure_count

    while True:

        # Machine operates until the next failure
        time_to_failure = random.expovariate(1 / MTBF)

        remaining_time = SIMULATION_TIME - env.now

        if remaining_time <= 0:
            break

        actual_operating_time = min(
            time_to_failure,
            remaining_time
        )

        yield env.timeout(actual_operating_time)

        operating_time += actual_operating_time

        if env.now >= SIMULATION_TIME:
            break

        # Machine failure occurs
        failure_count += 1

        repair_time = random.expovariate(1 / MTTR)

        remaining_time = SIMULATION_TIME - env.now

        actual_downtime = min(
            repair_time,
            remaining_time
        )

        yield env.timeout(actual_downtime)

        downtime += actual_downtime

        if env.now >= SIMULATION_TIME:
            break


# --------------------------------------------------
# 4. MAIN SIMULATION
# --------------------------------------------------

def main():

    random.seed(RANDOM_SEED)

    env = simpy.Environment()

    env.process(machine_process(env))

    env.run(until=SIMULATION_TIME)

    total_time = operating_time + downtime

    simulated_availability = operating_time / total_time

    theoretical_availability = (
        MTBF / (MTBF + MTTR)
    )

    print("\n========== MACHINE BREAKDOWN SIMULATION ==========")

    print(f"MTBF: {MTBF} minutes")
    print(f"MTTR: {MTTR} minutes")
    print(f"Simulation time: {SIMULATION_TIME} minutes")

    print("\n--- SIMULATION RESULTS ---")

    print(f"Failure count: {failure_count}")
    print(f"Operating time: {operating_time:.2f} minutes")
    print(f"Downtime: {downtime:.2f} minutes")

    print(
        f"Simulated availability: "
        f"{simulated_availability:.4%}"
    )

    print(
        f"Theoretical availability: "
        f"{theoretical_availability:.4%}"
    )

    print("\n==================================================")


if __name__ == "__main__":
    main()
