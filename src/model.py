from dataclasses import dataclass

@dataclass(frozen=True)
class Vehicle:
    purchase_price: float
    resale_values: tuple
    annual_km: tuple
    fuel_efficiency_kmpl: tuple
    fuel_price: float

    @property
    def max_age(self):
        return len(self.resale_values)

    def fuel_cost(self, age):
        return self.annual_km[age-1] / self.fuel_efficiency_kmpl[age-1] * self.fuel_price

    def depreciation_cost(self, age):
        previous = self.purchase_price if age == 1 else self.resale_values[age-2]
        current = self.resale_values[age-1]
        return max(0.0, previous - current)

    def holding_cost(self, age):
        return self.depreciation_cost(age) + self.fuel_cost(age)
