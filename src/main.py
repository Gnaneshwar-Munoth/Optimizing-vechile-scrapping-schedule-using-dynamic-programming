from pathlib import Path
from .analysis import load_vehicle, plot_cost_by_age
from .dynamic_programming import solve_replacement_problem

def main():
    root = Path(__file__).resolve().parents[1]
    vehicle = load_vehicle(root/"data/vehicle_parameters.csv")
    horizon = vehicle.max_age
    solution = solve_replacement_problem(vehicle, horizon)
    baseline = sum(vehicle.holding_cost(a) for a in range(1, horizon+1))
    saving = baseline - solution.total_cost
    pct = 100*saving/baseline if baseline else 0
    print("VEHICLE SCRAPPING / REPLACEMENT OPTIMIZATION")
    print(f"Planning horizon: {horizon} years")
    print(f"Baseline cost: {baseline:,.2f}")
    print(f"DP optimized cost: {solution.total_cost:,.2f}")
    print(f"Saving vs baseline: {pct:.2f}%")
    print(f"Replacement years: {solution.replacement_years}")
    plot_cost_by_age(vehicle, root/"results/vehicle_cost_by_age.png")

if __name__ == "__main__":
    main()
