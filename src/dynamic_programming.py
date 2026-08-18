from dataclasses import dataclass

@dataclass
class DPSolution:
    total_cost: float
    replacement_years: list
    keep_cost_by_age: list

def solve_replacement_problem(vehicle, horizon):
    if horizon < 1 or horizon > vehicle.max_age:
        raise ValueError("Invalid planning horizon")

    keep = [0.0] * (horizon + 1)
    for age in range(1, horizon + 1):
        keep[age] = keep[age-1] + vehicle.holding_cost(age)

    dp = [float("inf")] * (horizon + 1)
    prev = [-1] * (horizon + 1)
    dp[0] = 0.0

    for year in range(1, horizon + 1):
        for duration in range(1, year + 1):
            candidate = dp[year-duration] + keep[duration]
            if candidate < dp[year]:
                dp[year] = candidate
                prev[year] = duration

    durations = []
    year = horizon
    while year > 0:
        durations.append(prev[year])
        year -= prev[year]
    durations.reverse()

    replacement_years = []
    cumulative = 0
    for duration in durations[:-1]:
        cumulative += duration
        replacement_years.append(cumulative)

    return DPSolution(dp[horizon], replacement_years, keep[1:])
