
# dcflib

**A compact Python library for Discounted Cash Flow (DCF) modeling and valuation.**

`dcflib` helps analysts, investors, and developers perform core financial calculations such as NPV, IRR, payback period, WACC, and Monte Carlo simulation for uncertainty modeling.

---

## What it does

`dcflib` provides:
- `discounted(cashflows: list[float], discount_rate: float) -> list[float]`: Calculate the present value of each cashflow using a given discount rate.
- `npv(cashflows: list[float], discount_rate: float) -> float`: Calculate Net Present Value of a series of cashflows.
- `irr(cashflows: list[float], guess: float = 0.1, tol: float = 1e-6, max_iter: int = 1000) -> float`: Estimate the Internal Rate of Return.
- `payback_period(cashflows: list[float], discount_rate: float) -> float`: Find the time needed to break even.
- `wacc(equity: float, debt: float, cost_equity: float, cost_debt: float, tax_rate: float) -> float`: Compute the Weighted Average Cost of Capital.
- `monte_carlo_dcf(initial_cashflow: float, growth: float, std_growth: float, discount_rate: float, forecast_time: int = 5, trials: int = 1000, return_paths: bool = False) -> Union[list[float], tuple[list[float], list[list[float]]]]`: Run risk-adjusted DCF simulations.
- `plot_cashflow(cashflows: list[float], title: str = "Cashflow Over Time", time_unit: str = "years", cashflow_unit: str = "USD") -> None`, `tabulate_cashflow(cashflows: list[float], discount_rate: float, title: str = "Cashflow Discounting Table", time_unit: str = "years", cashflow_unit: str = "USD") -> None`: Visualize and summarize results.
- `plot_monte_carlo_distribution(npvs: list[float], bins: int = 50) -> None`, `plot_monte_carlo_paths(cashflow_paths: list[list[float]], title: str = "Monte Carlo Cashflow Paths", time_unit: str = "Years", cashflow_unit: str = "USD") -> None:`: Visualize the distribution and evolution of simulated cashflows across multiple trials.
- `generate_cashflow_scenario(base: float, growth: float, periods: int) -> list[float]`: Generate synthetic cashflow data with deterministic constant growht (useful for testing or baseline projections).



## Installation

### Requirements
- Python 3.8 or later
- `numpy`
- `matplotlib`

Once you have [installed python](https://docs.python.org/3/using/unix.html#getting-and-installing-the-latest-version-of-python), clone the repository, and set up the environment. The example below uses a virtual environment to avoid conflicts with your system Python installation.
    
```bash
    git clone git@gits-15.sys.kth.se:grudat25/nobrant-ovn7.git
    cd nobrant-ovn7
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
```

## Example usage

```python
from dcflib import npv, irr, wacc

cashflows = [-1000, 200, 300, 400, 500]
discount_rate = 0.08

print("NPV:", npv(cashflows, discount_rate))
print("IRR:", irr(cashflows))
print("WACC:", wacc(equity=600, debt=400, cost_equity=0.1, cost_debt=0.05, tax_rate=0.2))
```

See example.py for more examples.

## Roadmap
* The API of this library is frozen
* Version numbers adhere to [semantic versioning](http://semver.org/).

## License
This project is licensed under the [MIT License](./LICENSE.md).




Emil Nobrant - [nobrant](https://gits-15.sys.kth.se/nobrant).