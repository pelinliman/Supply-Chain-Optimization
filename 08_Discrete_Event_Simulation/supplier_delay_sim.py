
import random

# MODEL PARAMETERS
INITIAL_STOCK_DAYS = 3
PLANNED_DELIVERY_DAYS = 2
AVERAGE_SUPPLIER_DELAY = 0.5

SIMULATION_TIME = 90
RANDOM_SEED = 42


def run_simulation():
    random.seed(RANDOM_SEED)

    current_time = 0.0
    production_time = 0.0
    downtime = 0.0

    delivery_count = 0
    stockout_count = 0
    total_delay = 0.0

    while current_time < SIMULATION_TIME:

        delay = random.expovariate(1 / AVERAGE_SUPPLIER_DELAY)
        lead_time = PLANNED_DELIVERY_DAYS + delay

        # Time remaining in the simulation
        remaining_time = SIMULATION_TIME - current_time

        # Production operates while inventory is available
        operating_period = min(INITIAL_STOCK_DAYS, lead_time, remaining_time)

        production_time += operating_period
        current_time += operating_period

        # Simulation ends before the next delivery
        if lead_time > remaining_time:
            remaining_stockout = max(
                0,
                remaining_time - operating_period
            )
            downtime += remaining_stockout
            current_time += remaining_stockout
            break

        # Stock runs out before delivery
        if lead_time > INITIAL_STOCK_DAYS:
            stockout_duration = lead_time - INITIAL_STOCK_DAYS
            stockout_count += 1
            downtime += stockout_duration
            current_time += stockout_duration

        # Delivery arrives and the next cycle begins
        delivery_count += 1
        total_delay += delay

    accounted_time = production_time + downtime

    print("========== SUPPLIER DELAY SIMULATION ==========")
    print(f"Simulation period: {SIMULATION_TIME} days")
    print(f"Initial stock coverage: {INITIAL_STOCK_DAYS} days")
    print(f"Planned delivery time: {PLANNED_DELIVERY_DAYS} days")
    print(f"Average supplier delay: {AVERAGE_SUPPLIER_DELAY} days")

    print("\n--- SIMULATION RESULTS ---")
    print(f"Completed deliveries: {delivery_count}")
    print(f"Stockout events: {stockout_count}")
    print(f"Production operating time: {production_time:.2f} days")
    print(f"Production downtime: {downtime:.2f} days")
    print(f"Production operating rate: {production_time / SIMULATION_TIME * 100:.2f}%")
    print(f"Downtime rate: {downtime / SIMULATION_TIME * 100:.2f}%")

    print("\n--- TIME VALIDATION ---")
    print(f"Accounted time: {accounted_time:.2f} days")
    print(f"Unaccounted time: {SIMULATION_TIME - accounted_time:.6f} days")

    if delivery_count > 0:
        print(f"Average delay: {total_delay / delivery_count:.2f} days")


if __name__ == "__main__":
    run_simulation()
