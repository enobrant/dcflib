
# dcflib

**A compact Python library for Discounted Cash Flow (DCF) modeling and valuation.**

`dcflib` helps analysts, investors, and developers perform core financial calculations such as NPV, IRR, payback period, WACC, and Monte Carlo simulation for uncertainty modeling.

---

## What it does

`dcflib` provides:
- `discounted()`: Calculate the present value of each cashflow using a given discount rate.
- `npv()`: Calculate Net Present Value of a series of cashflows.
- `irr()`: Estimate the Internal Rate of Return.
- `payback_period()`: Find the time needed to break even.
- `wacc()`: Compute the Weighted Average Cost of Capital.
- `monte_carlo_dcf()`: Run risk-adjusted DCF simulations.
- `plot_cashflow()`, `tabulate_cashflow()`: Visualize and summarize results.
- `plot_monte_carlo_distribution()`, `plot_monte_carlo_paths()`: Visualize the distribution and evolution of simulated cashflows across multiple trials.
- `generate_cashflow_scenario()`: Generate synthetic cashflow data with deterministic constant growht (useful for testing or baseline projections).

## Installation

### Requirements
- Python 3.8 or later
- `numpy`
- `matplotlib`

Once you have [installed python](https://docs.python.org/3/using/unix.html#getting-and-installing-the-latest-version-of-python), clone the repository and, set up the environment. The example below uses a virtual environment to avoid conflicts with your system Python installation.
    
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
* Version numbers adhere to [semantic versioning](http://semver.org/).
* The next milestone is the full implementation of all core financial functions in `dcflib.py`.

## License
This project is licensed under the [MIT License](./LICENSE.md).




Emil Nobrant - [nobrant](https://gits-15.sys.kth.se/nobrant).