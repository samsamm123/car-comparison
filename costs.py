def yearly_energy_cost(usage_per_100km, km_per_year, price_per_unit):
    return usage_per_100km * km_per_year / 100 * price_per_unit

print(f"Petrol: {yearly_energy_cost(8, 15000, 2.00)}")
print(f"Hybrid: {yearly_energy_cost(4.5, 15000, 2.00)}")
print(f"EV: {yearly_energy_cost(16, 15000, 0.30)}")