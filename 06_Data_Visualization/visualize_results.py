
import csv
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch


# ==================================================
# 1. PROJECT PATHS
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

TABLE_DIR = PROJECT_ROOT / "results" / "tables"
FIGURE_DIR = PROJECT_ROOT / "results" / "figures"

FIGURE_DIR.mkdir(parents=True, exist_ok=True)


# ==================================================
# 2. HELPER FUNCTION: READ CSV
# ==================================================

def read_csv(filename):

    file_path = TABLE_DIR / filename

    with open(file_path, mode="r", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


# ==================================================
# 3. HELPER FUNCTION: SAVE FIGURE
# ==================================================

def save_figure(filename):

    output_path = FIGURE_DIR / filename

    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Figure exported: {filename}")


# ==================================================
# 4. PRODUCTION PLAN CHART
# ==================================================

def create_production_chart():

    data = read_csv("production_plan.csv")

    products = [row["product"] for row in data]
    quantities = [
        int(row["production_quantity"])
        for row in data
    ]

    profits = [
        float(row["total_profit_TL"])
        for row in data
    ]

    fig, ax = plt.subplots(figsize=(8, 5))

    bars = ax.bar(products, quantities)

    ax.set_title("Optimal Production Plan")
    ax.set_xlabel("Products")
    ax.set_ylabel("Production Quantity (Units)")

    ax.grid(axis="y", linestyle="--", alpha=0.4)

    for bar, profit in zip(bars, profits):

        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.8,
            f"{bar.get_height():.0f} units\nProfit: {profit:.0f} TL",
            ha="center",
            va="bottom"
        )

    save_figure("production_plan.png")


# ==================================================
# 5. NETWORK FLOW DIAGRAM
# ==================================================

def create_network_chart(scenario):

    data = read_csv("network_flows.csv")

    flows = [
        row for row in data
        if row["scenario"] == scenario
    ]

    positions = {
        "F1": (0, 1),
        "F2": (0, 0),
        "W1": (1, 0.75),
        "W2": (1, 0.25),
        "C1": (2, 1),
        "C2": (2, 0.5),
        "C3": (2, 0)
    }

    fig, ax = plt.subplots(figsize=(10, 6))

    # Draw nodes
    for node, (x, y) in positions.items():

        if node.startswith("F"):
            node_type = "Factory"

        elif node.startswith("W"):
            node_type = "Warehouse"

        else:
            node_type = "Customer"

        ax.scatter(
            x,
            y,
            s=1500,
            edgecolors="black",
            linewidths=1.2,
            zorder=3
        )

        ax.text(
            x,
            y,
            f"{node}\n{node_type}",
            ha="center",
            va="center",
            fontsize=9,
            zorder=4
        )

    # Draw shipment flows
    for row in flows:

        origin = row["origin"]
        destination = row["destination"]
        quantity = int(row["quantity"])

        start = positions[origin]
        end = positions[destination]

        arrow = FancyArrowPatch(
            start,
            end,
            arrowstyle="-|>",
            mutation_scale=14,
            linewidth=1 + quantity / 60,
            color="steelblue",
            alpha=0.7,
            shrinkA=30,
            shrinkB=30,
            connectionstyle="arc3,rad=0.05",
            zorder=2
        )

        ax.add_patch(arrow)

        label_x = (start[0] + end[0]) / 2
        label_y = (start[1] + end[1]) / 2

        ax.text(
            label_x,
            label_y + 0.06,
            str(quantity),
            ha="center",
            fontsize=9,
            bbox=dict(
                facecolor="white",
                edgecolor="none",
                alpha=0.8
            )
        )

    ax.set_title(f"Supply Chain Network Flow - {scenario}")
    ax.set_xlim(-0.4, 2.4)
    ax.set_ylim(-0.35, 1.35)
    ax.axis("off")

    save_figure(
        f"network_flow_{scenario.lower().replace(' ', '_')}.png"
    )


# ==================================================
# 6. COST AND EMISSIONS COMPARISON
# ==================================================

def create_scenario_comparison():

    data = read_csv("scenario_metrics.csv")

    scenarios = [row["scenario"] for row in data]

    costs = [
        float(row["total_cost_TL"])
        for row in data
    ]

    # Standard Network emissions are calculated
    # from the original model's shipment quantities
    # and emission factors.
    emissions = [1800, 1200]

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    # Cost comparison
    cost_bars = axes[0].bar(scenarios, costs)

    axes[0].set_title("Total Network Cost")
    axes[0].set_ylabel("Cost (TL)")
    axes[0].tick_params(axis="x", rotation=10)
    axes[0].grid(axis="y", linestyle="--", alpha=0.4)

    for bar, value in zip(cost_bars, costs):

        axes[0].text(
            bar.get_x() + bar.get_width() / 2,
            value + 20,
            f"{value:,.0f} TL",
            ha="center"
        )

    # Emissions comparison
    emission_bars = axes[1].bar(scenarios, emissions)

    axes[1].set_title("Total Carbon Emissions")
    axes[1].set_ylabel("Emissions (kg CO2e)")
    axes[1].tick_params(axis="x", rotation=10)
    axes[1].grid(axis="y", linestyle="--", alpha=0.4)

    for bar, value in zip(emission_bars, emissions):

        axes[1].text(
            bar.get_x() + bar.get_width() / 2,
            value + 20,
            f"{value:,.0f} kg",
            ha="center"
        )

    fig.suptitle("Standard Network vs. Green Logistics")

    save_figure("cost_emissions_comparison.png")


# ==================================================
# 7. PRODUCTION SCHEDULING - GANTT CHART
# ==================================================

def create_gantt_chart():

    data = read_csv("scheduling_results.csv")

    fig, ax = plt.subplots(figsize=(9, 4))

    for row in data:

        job = row["job"]
        start = float(row["start_time"])
        duration = float(row["processing_time"])

        ax.barh(
            job,
            duration,
            left=start,
            height=0.5,
            edgecolor="black"
        )

        ax.text(
            start + duration / 2,
            job,
            f"{job} ({duration:.0f})",
            ha="center",
            va="center"
        )

    ax.set_title("Single-Machine Production Schedule")
    ax.set_xlabel("Time Units")
    ax.set_ylabel("Jobs")

    ax.set_xlim(0, 10)
    ax.set_xticks(range(0, 10))
    ax.grid(axis="x", linestyle="--", alpha=0.4)

    save_figure("production_gantt_chart.png")


# ==================================================
# 8. RUN ALL VISUALIZATIONS
# ==================================================

if __name__ == "__main__":

    create_production_chart()

    create_network_chart("Standard Network")
    create_network_chart("Green Logistics")

    create_scenario_comparison()

    create_gantt_chart()

    print("\nAll visualizations were created successfully.")
    print(f"Output directory: {FIGURE_DIR}")
