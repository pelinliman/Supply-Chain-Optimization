
import math
from statistics import mean


# --------------------------------------------------
# 1. THEORETICAL QUEUEING METRICS: M/M/c
# --------------------------------------------------

def calculate_theoretical_metrics(
    arrival_rate,
    service_rate,
    server_capacity
):
    """
    Calculate theoretical M/M/c queueing metrics
    using the Erlang-C formula.

    Rates are expressed in trucks per hour.
    """

    lam = arrival_rate
    mu = service_rate
    c = server_capacity

    if lam <= 0 or mu <= 0 or c < 1:
        raise ValueError("Rates must be positive and capacity >= 1.")

    a = lam / mu
    rho = a / c

    if rho >= 1:
        raise ValueError(
            "The system is unstable: arrival rate must be "
            "lower than total service capacity."
        )

    sum_terms = sum(
        (a ** n) / math.factorial(n)
        for n in range(c)
    )

    last_term = (
        (a ** c) /
        (math.factorial(c) * (1 - rho))
    )

    P0 = 1 / (sum_terms + last_term)

    Lq = (
        P0 * (a ** c) * rho /
        (math.factorial(c) * (1 - rho) ** 2)
    )

    L = Lq + a

    Wq = Lq / lam
    W = Wq + (1 / mu)

    return {
        "utilization": rho,
        "P0": P0,
        "Lq": Lq,
        "L": L,
        "Wq_minutes": Wq * 60,
        "W_minutes": W * 60
    }


# --------------------------------------------------
# 2. SIMULATION PERFORMANCE METRICS
# --------------------------------------------------

def calculate_simulation_metrics(
    waiting_times,
    system_times,
    busy_intervals,
    warmup_time,
    simulation_time,
    server_capacity
):
    """
    Calculate empirical simulation metrics.

    Time values are expressed in minutes.
    """

    observation_window = simulation_time - warmup_time

    if observation_window <= 0:
        raise ValueError("Simulation time must exceed warm-up time.")

    if not waiting_times or not system_times:
        raise ValueError("No completed customers available for analysis.")

    completed = len(waiting_times)

    effective_arrival_rate = (
        completed / observation_window
    ) * 60

    avg_waiting_time = mean(waiting_times)
    avg_system_time = mean(system_times)

    # Little's Law estimates
    Lq = effective_arrival_rate * avg_waiting_time / 60
    L = effective_arrival_rate * avg_system_time / 60

    # Server utilization
    busy_time = sum(
        max(
            0,
            min(end, simulation_time) - max(start, warmup_time)
        )
        for start, end in busy_intervals
    )

    utilization = (
        busy_time /
        (server_capacity * observation_window)
    )

    return {
        "completed": completed,
        "arrival_rate": effective_arrival_rate,
        "utilization": utilization,
        "Lq": Lq,
        "L": L,
        "Wq_minutes": avg_waiting_time,
        "W_minutes": avg_system_time
    }


# --------------------------------------------------
# 3. RELATIVE ERROR
# --------------------------------------------------

def calculate_relative_error(simulated, theoretical):

    if theoretical == 0:
        return None

    return (
        abs(simulated - theoretical) /
        abs(theoretical)
    ) * 100

