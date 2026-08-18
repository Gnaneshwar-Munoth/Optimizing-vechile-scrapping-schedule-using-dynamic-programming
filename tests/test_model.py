from src.model import Vehicle
from src.dynamic_programming import solve_replacement_problem

def vehicle():
    return Vehicle(100000,(85000,72000,60000,50000,42000),(12000,)*5,(18,17,16,15,14),100)

def test_fuel_cost():
    assert vehicle().fuel_cost(1) == 12000/18*100

def test_depreciation_nonnegative():
    v=vehicle()
    assert all(v.depreciation_cost(a)>=0 for a in range(1,6))

def test_dp():
    s=solve_replacement_problem(vehicle(),5)
    assert s.total_cost > 0
