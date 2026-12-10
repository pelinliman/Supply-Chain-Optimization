
import csv
from pathlib import Path


# ==================================================
# 1. OUTPUT DIRECTORY
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_ROOT / "results" / "tables"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# ==================================================
# 2. HELPER FUNCTION: EXPORT DATA TO CSV
# ==================================================

def export_csv(filename, headers, rows):

    file_path = OUTPUT_DIR / filename

    with open(file_path, mode="w", newline="", encoding="utf-8-sig") as file:

        writer = csv.DictWriter(file, fieldnames=headers)

        writer.writeheader()
        writer.writerows(rows)

    print(f"Exported: {file_path.name}")


# ==================================================
# 3. MODEL SUMMARY
# ==================================================

model_summary = [
    {
        "model": "Linear Programming",
        "objective_value": 2200,
        "unit": "TL",
        "status": "Optimal",
        "objective_type": "Profit Maximization"
    },
    {
        "model": "Network Design",
        "objective_value": 2050,
        "unit": "TL",
        "status": "Optimal baseline result",
        "objective_type": "Cost Minimization"
    },
    {
        "model": "Green Logistics",
        "objective_value": 2370,
        "unit": "TL",
        "status": "Optimal baseline result",
        "objective_type": "Cost Minimization"
    },
    {
        "model": "Single-Machine Scheduling",
        "objective_value": 29,
        "unit": "Weighted Time Units",
        "status": "Baseline result; solver status to be revalidated",
        "objective_type": "Weighted Completion Time Minimization"
    }
]

export_csv(
    "model_summary.csv",
    [
        "model",
        "objective_value",
        "unit",
        "status",
        "objective_type"
    ],
    model_summary
)


# ==================================================
# 4. LINEAR PROGRAMMING RESULTS
# ==================================================

production_results = [
    {
        "product": "Product X",
        "production_quantity": 40,
        "unit_profit_TL": 30,
        "total_profit_TL": 1200
    },
    {
        "product": "Product Y",
        "production_quantity": 20,
        "unit_profit_TL": 50,
        "total_profit_TL": 1000
    }
]

export_csv(
    "production_plan.csv",
    [
        "product",
        "production_quantity",
        "unit_profit_TL",
        "total_profit_TL"
    ],
    production_results
)


# ==================================================
# 5. NETWORK DESIGN AND GREEN LOGISTICS FLOWS
# ==================================================

network_flows = [
    # Standard network: factory to warehouse
    {
        "scenario": "Standard Network",
        "stage": "Inbound",
        "origin": "F1",
        "destination": "W2",
        "quantity": 60
    },
    {
        "scenario": "Standard Network",
        "stage": "Inbound",
        "origin": "F2",
        "destination": "W2",
        "quantity": 150
    },

    # Standard network: warehouse to customer
    {
        "scenario": "Standard Network",
        "stage": "Outbound",
        "origin": "W2",
        "destination": "C1",
        "quantity": 80
    },
    {
        "scenario": "Standard Network",
        "stage": "Outbound",
        "origin": "W2",
        "destination": "C2",
        "quantity": 70
    },
    {
        "scenario": "Standard Network",
        "stage": "Outbound",
        "origin": "W2",
        "destination": "C3",
        "quantity": 60
    },

    # Green network: factory to warehouse
    {
        "scenario": "Green Logistics",
        "stage": "Inbound",
        "origin": "F1",
        "destination": "W1",
        "quantity": 72
    },
    {
        "scenario": "Green Logistics",
        "stage": "Inbound",
        "origin": "F2",
        "destination": "W2",
        "quantity": 138
    },

    # Green network: warehouse to customer
    {
        "scenario": "Green Logistics",
        "stage": "Outbound",
        "origin": "W1",
        "destination": "C1",
        "quantity": 72
    },
    {
        "scenario": "Green Logistics",
        "stage": "Outbound",
        "origin": "W2",
        "destination": "C1",
        "quantity": 8
    },
    {
        "scenario": "Green Logistics",
        "stage": "Outbound",
        "origin": "W2",
        "destination": "C2",
        "quantity": 70
    },
    {
        "scenario": "Green Logistics",
        "stage": "Outbound",
        "origin": "W2",
        "destination": "C3",
        "quantity": 60
    }
]

export_csv(
    "network_flows.csv",
    [
        "scenario",
        "stage",
        "origin",
        "destination",
        "quantity"
    ],
    network_flows
)


# ==================================================
# 6. COST AND EMISSIONS REPORT
# ==================================================

scenario_metrics = [
    {
        "scenario": "Standard Network",
        "inbound_cost_TL": 810,
        "outbound_cost_TL": 640,
        "warehouse_opening_cost_TL": 600,
        "total_cost_TL": 2050,
        "inbound_emissions_kg": "",
        "outbound_emissions_kg": "",
        "total_emissions_kg": ""
    },
    {
        "scenario": "Green Logistics",
        "inbound_cost_TL": 702,
        "outbound_cost_TL": 568,
        "warehouse_opening_cost_TL": 1100,
        "total_cost_TL": 2370,
        "inbound_emissions_kg": 696,
        "outbound_emissions_kg": 504,
        "total_emissions_kg": 1200
    }
]

export_csv(
    "scenario_metrics.csv",
    [
        "scenario",
        "inbound_cost_TL",
        "outbound_cost_TL",
        "warehouse_opening_cost_TL",
        "total_cost_TL",
        "inbound_emissions_kg",
        "outbound_emissions_kg",
        "total_emissions_kg"
    ],
    scenario_metrics
)


# ==================================================
# 7. PRODUCTION SCHEDULING RESULTS
# ==================================================

schedule_results = [
    {
        "sequence": 1,
        "job": "B",
        "start_time": 0,
        "completion_time": 2,
        "processing_time": 2,
        "weight": 5,
        "weighted_completion_time": 10
    },
    {
        "sequence": 2,
        "job": "A",
        "start_time": 2,
        "completion_time": 5,
        "processing_time": 3,
        "weight": 2,
        "weighted_completion_time": 10
    },
    {
        "sequence": 3,
        "job": "C",
        "start_time": 5,
        "completion_time": 9,
        "processing_time": 4,
        "weight": 1,
        "weighted_completion_time": 9
    }
]

export_csv(
    "scheduling_results.csv",
    [
        "sequence",
        "job",
        "start_time",
        "completion_time",
        "processing_time",
        "weight",
        "weighted_completion_time"
    ],
    schedule_results
)


# ==================================================
# 8. COMPLETION MESSAGE
# ==================================================

print("\nAll baseline result files were exported successfully.")
print(f"Output directory: {OUTPUT_DIR}")
