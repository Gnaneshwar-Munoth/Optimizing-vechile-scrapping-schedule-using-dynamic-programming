from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from .model import Vehicle

def load_vehicle(path):
    df = pd.read_csv(path).sort_values("age")
    required = {"age","purchase_price","resale_value","annual_km","fuel_efficiency_kmpl","fuel_price"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    return Vehicle(
        purchase_price=float(df.purchase_price.iloc[0]),
        resale_values=tuple(df.resale_value.astype(float)),
        annual_km=tuple(df.annual_km.astype(float)),
        fuel_efficiency_kmpl=tuple(df.fuel_efficiency_kmpl.astype(float)),
        fuel_price=float(df.fuel_price.iloc[0])
    )

def plot_cost_by_age(vehicle, output_path):
    ages = list(range(1, vehicle.max_age+1))
    depreciation = [vehicle.depreciation_cost(a) for a in ages]
    fuel = [vehicle.fuel_cost(a) for a in ages]
    fig, ax = plt.subplots(figsize=(9,5))
    ax.plot(ages, depreciation, marker="o", label="Annual depreciation")
    ax.plot(ages, fuel, marker="o", label="Annual fuel cost")
    ax.set(xlabel="Vehicle age (years)", ylabel="Cost", title="Vehicle Cost Components by Age")
    ax.grid(True, alpha=.25)
    ax.legend()
    fig.tight_layout()
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=180)
    plt.close(fig)
