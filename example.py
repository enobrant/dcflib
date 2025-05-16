# Emil Nobrant, grudat25
# File name: example.py
# Date: 2025-05-15
# Description:
#   Example usage of the dcflib financial analysis library.

from dcflib import *

# Basic Cashflow Analysis
cashflows = [-1000, 200, 300, 400, 500]
discount_rate = 0.08

print("Discounted cashflows:", discounted(cashflows, discount_rate))
print("NPV:", npv(cashflows, discount_rate))
print("IRR:", irr(cashflows))
print("Payback period:", payback_period(cashflows, discount_rate))
print("WACC:", wacc(equity=600, debt=400, cost_equity=0.1, cost_debt=0.05, tax_rate=0.2))

# Visualization of a single scenario
plot_cashflow(cashflows, title="Example Cashflow")
tabulate_cashflow(cashflows, discount_rate)

# Synthetic growth scenario for testing or modeling
synthetic = generate_cashflow_scenario(base=100, growth=0.05, periods=5)
print("Generated cashflow scenario:", synthetic)

# Monte Carlo Simulation
npvs, paths = monte_carlo_dcf(
    initial_cashflow=100,
    growth=0.05,
    std_growth=0.02,
    discount_rate=0.08,
    forecast_time=5,
    trials=100,
    return_paths=True
)

# Monte Carlo Visualizations
plot_monte_carlo_distribution(npvs)
plot_monte_carlo_paths(paths)