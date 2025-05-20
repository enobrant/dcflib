# Emil Nobrant, grudat25
# File name: dcflib.py
# Date: 2025-05-15
# Description:
#   A compact financial analysis library for Discounted Cash Flow (DCF) modeling.
#   Includes core valuation functions like NPV, IRR, payback period, WACC, and
#   Monte Carlo simulation for uncertainty modeling.

from typing import Union
import matplotlib.pyplot as plt
import numpy as np


def discounted(cashflows: list[float], discount_rate: float) -> list[float]:
    """Calculate the discounted cashflows of a series of cashflows.
    
    Each cashflow is discounted to its present value using the given
    discount rate. The cashflows are assumed to occur at equal time intervals,
    starting at t = 0.

    Time complexity:
        O(n), where n is the number of cashflows.

    Args:
        cashflows: A list of cash flows, where the first element is typically the negative initial investment.
        discount_rate: The discount rate per period as a decimal (e.g. 0.10 for 10%).
        
    Returns:
        A list of discounted cashflows.
    """
    return [cf / (1+discount_rate)**t for t, cf in enumerate(cashflows)]


def npv(cashflows: list[float], discount_rate: float) -> float:
    """Calculate Net Present Value (NPV) of a series of cashflows.
    
    Each cashflow is discounted to its present value using the given
    discount rate. The cashflows are assumed to occur at equal time intervals,
    starting at t = 0.

    Time complexity:
        O(n), where n is the number of cashflows.

    Args:
        cashflows: A list of cash flows, where the first element is typically the negative initial investment.
        discount_rate: The discount rate per period as a decimal (e.g. 0.10 for 10%).
        
    Returns:
        The Net Present Value of the series of cashflows.
    """
    return sum(discounted(cashflows, discount_rate))


def irr(cashflows: list[float], guess: float = 0.1, tol: float = 1e-6, max_iter: int = 1000) -> float:
    """Estimate the Internal Rate of Return (IRR) using the Newton-Raphson method.
    
    The IRR is the discount rate that makes the Net Present Value (NPV) of
    cashflows equal to zero.

    Time Complexity: 
        O(n * k), where n is the number of cashflows and k is the number of iterations (max_iter).

    Args:
        cashflows: A list of cash flows, where the first element is typically the negative initial investment.
        guess: Initial guess for the IRR.
        tol: Tolerance for convergence.
        max_iter: Maximum number of iterations allowed.
    
    Returns:
        The estimated IRR as a decimal.

    Raises:
        ValueError: If the IRR does not converge withtin the allowed iterations.
    """
    rate = guess
    for _ in range(max_iter):
        npv_curr = npv(cashflows, rate)
        d_npv = sum(-t * cf / (1+rate)**(t+1) for t, cf in enumerate(cashflows))

        if abs(npv_curr) < tol:
            return rate
        if d_npv == 0:
            break
        rate -= npv_curr / d_npv

    raise ValueError("IRR calculation did not converge.")


def payback_period(cashflows: list[float], discount_rate: float) -> float:
    """Calculate payback period: the time it takes for cumulative cashflow to become >= 0.
    
    Time Complexity: 
        O(n), where n is the number of cashflows.

    Args:
        cashflows: A list of cash flows, where the first element is typically the negative initial investment.
    Returns:
        Payback time in years (including fractional year if needed).
        If never paid back, returns float("inf"). 
    """
    cumulative = 0.0
    discounted_cashflows = discounted(cashflows, discount_rate)
    for t in range(len(discounted_cashflows)):
        # Interpolate within year
        cumulative += discounted_cashflows[t]
        if cumulative >= 0:
            remaining = discounted_cashflows[t] - cumulative
            if discounted_cashflows[t] != 0:
                fraction = remaining / discounted_cashflows[t] 
            else:
                fraction = 0
            return t - 1 + fraction
    return float("inf")
        

def wacc(equity: float, debt: float, cost_equity: float, cost_debt: float, tax_rate: float) -> float:
    """Calculate Weighted Average Cost of Capital (WACC).
    
    Time Complexity: 
        O(1)

    Args:
        equity: Market value of equity.
        debt: Market value of debt.
        cost_equity: Cost of equity (as a decimal, e.g. 0.05 for 5%).
        cost_debt: Cost of debt (as a decimal, e.g. 0.10 for 10%).
        tax_rate: Corporate tax rate (as a decimal, e.g. 0.21 for 21%).

    Returns:
        The Weighted Average Cost of Capital (WACC), as a decimal.
    """
    total = equity + debt

    return (
        (equity / total) * cost_equity +
        (debt / total) * cost_debt * (1-tax_rate)
    )


def monte_carlo_dcf(
    initial_cashflow: float, 
    growth: float, 
    std_growth: float, 
    discount_rate: float, 
    forecast_time: int = 5, 
    trials: int = 1000, 
    return_paths: bool = False
) -> Union[list[float], tuple[list[float], list[list[float]]]]:
    """Run Monte Carlo simulation for DCF valuation using random growth rates sampled from a normal distribution.
    
    Time Complexity: 
        O(t * n), where t is forecast_time and n is the number of trials.

    Args:
    initial_cashflow: Starting cashflow value for first time period.
    growth: Expected annual growth rate of cashflows (mean of normal distribution).
    std_growth: Standard deviation of annual growth rate (volatility).
    discount_rate: Discount rate used to compute the present value of future cashflows.
    forecast_time: Number of periods to simulate.
    trials: Number of Monte Carlo simulations to run.
    return_paths: If True, also return the list of all simulated cashflow paths.
    
    Returns:
        List of simulated NPV, one for each trial, if return_paths is False.
        A tuple containing the list of NPV values and the list of simulated cashflow paths otherwise.
    """
    npvs = []
    paths = []
    for _ in range(trials):
        growth_path = np.random.normal(growth, std_growth, size=forecast_time)
        cashflow_path = [
            initial_cashflow * (1 + growth_path[t]) for t in range(forecast_time)
        ]
        paths.append(cashflow_path)
        npvs.append(npv(cashflow_path, discount_rate))
    return (npvs, paths) if return_paths else npvs


def plot_cashflow(cashflows: list[float], title: str = "Cashflow Over Time", time_unit: str = "years", cashflow_unit: str = "USD") -> None:
    """Plot the original cashflow over time.
    
    Time Complexity: 
        O(n), where n is the number of cashflows (due to plotting each bar).

    Args:
        cashflows: A list of cash flows, where the first element is typically the negative initial investment.
        title: Plot title.
        time_unit: Label unit for the x-axis.
        cashflow_unit: Label unit for the y-axis.

    Returns:
        None.
    """
    periods = range(len(cashflows))
    plt.figure(title, figsize=(8, 4))
    plt.bar(periods, cashflows, color="skyblue", edgecolor="black")
    plt.axhline(0, color="gray", linewidth=1)
    plt.xlabel(f"Time period ({time_unit})")
    plt.ylabel(f"Cashflow ({cashflow_unit})")
    plt.title(title)
    plt.tight_layout()
    plt.grid(axis='y', linestyle="--", alpha=0.6)
    plt.show()


def tabulate_cashflow(cashflows: list[float], discount_rate: float, title: str = "Cashflow Discounting Table", time_unit: str = "years", cashflow_unit: str = "USD") -> None:
    """Print table of cashflows, discounted value, and cumulative NPV.
    
    Time Complexity: 
        O(n), where n is the number of cashflows.

    Args:
        cashflows: A list of cash flows, where the first element is typically the negative initial investment.
        discount_rate: Discount rate used to compute present values (as decimal).
        title: Title of the table.
        time_unit: Label unit for the time column.
        cashflow_unit: Label unit for the value columns.
        
    Returns:
        None.
    """
    years = range(len(cashflows))
    discounted_cashflows = discounted(cashflows, discount_rate) 
    cumulative = []
    cumulative_sum = 0
    for d in discounted_cashflows:
        cumulative_sum += d
        cumulative.append(cumulative_sum)

    # Prepare table data
    table_data = [
        [year, f"{cf:,.2f}", f"{d:,.2f}", f"{c:,.2f}"]
        for year, cf, d, c in zip(years, cashflows, discounted_cashflows, cumulative)
    ]

    column_labels = [f"Year ({time_unit})", f"Cashflow ({cashflow_unit})", f"Discounted ({cashflow_unit})", f"Cumulative NPV ({cashflow_unit})"]
    fig, ax  = plt.subplots(figsize=(8,4))
    fig.canvas.manager.set_window_title(title)
    ax.axis("off")
    
    table = ax.table(
        cellText=table_data,
        colLabels=column_labels,
        cellLoc="right",
        loc="center"
    )
    
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1.2, 1.2)
    
    plt.title(title, pad=20)
    plt.show()


def plot_monte_carlo_distribution(npvs: list[float], bins: int = 50) -> None:
    """Plot histogram of Monte Carlo simulation NPV results.
    
    Time Complexity: 
        O(n), where n is the number of NPV simulations.

    Args:
        npvs: List of simulated NPV values from Monte Carlo trials.
        bins: Number of histogram bins to group NPV values.

    Returns:
        None.
    """
    plt.figure(figsize=(10,6))
    plt.hist(npvs, bins=bins, color="steelblue", edgecolor="black")

    mean_npv = sum(npvs) / len(npvs)
    plt.axvline(x=0, color="red", linestyle="--", label="Break-even (NPV = 0)")
    plt.axvline(x=mean_npv, color="black", linestyle=':', label=f"Mean NPV = {mean_npv:,.0f}")

    plt.title("Monte Carlo Simulation: Distribution of NPV", fontsize=14)
    plt.xlabel("Net Present Value (NPV)", fontsize=12)
    plt.ylabel("Frequency", fontsize=12)
    plt.grid(axis='y', linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.show()


def plot_monte_carlo_paths(
    cashflow_paths: list[list[float]],
    title: str = "Monte Carlo Cashflow Paths",
    time_unit: str = "Years",
    cashflow_unit: str = "USD"
) -> None:
    """Plot all cashflow paths generated in Monte Carlo simulation.
    
    Time Complexity: 
        O(n * t), where n is number of paths and t is forecast time per path.

    Args:
        cashflow_paths: List of cashflow paths.
        title: Plot title.
        time_unit: Label unit for the x-axis.
        cashflow_unit: Label unit for the y-axis.

    Returns:
        None.
    """
    forecast_time = len(cashflow_paths[0])
    periods = range(1, forecast_time + 1)
    plt.figure(figsize=(10,6))
    for path in cashflow_paths:
        plt.plot(periods, path, color="steelblue", alpha=0.6)

    plt.title(title, fontsize=14)
    plt.xlabel(f"Time ({time_unit})", fontsize=12)
    plt.ylabel(f"Cashflow ({cashflow_unit})", fontsize=12)
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.show()


def generate_cashflow_scenario(base: float, growth: float, periods: int) -> list[float]:
    """Generate a synthetic growing cashflow scenario with constant growth (primarily used for testing).
    
    Time Complexity: 
        O(n), where n is the number of periods.

    Args:
        base: Initial cashflow value at period 0.
        growth: Constant growth rate per period (e.g., 0.5 for 5%).
        periods: Number of future periods to generate.

    Returns:
        A list of cashflows, starting with base, followed by periods number of values with compounded growth.
    """
    return [base * (1 + growth) ** t for t in range(periods + 1)]