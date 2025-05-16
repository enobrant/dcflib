# Emil Nobrant, grudat25
# File name: test_dcflib.py
# Date: 2025-05-15
# Description:
#   Unit test for the dcflib.py module using the built-in unittest framework.
#   Covers NPV, IRR, payback period, WACC, and core Monte Carlo functionality.

import unittest
import matplotlib
matplotlib.use("Agg") # headless test environment
import matplotlib.pyplot as plt

from dcflib import (
    discounted, 
    npv, 
    irr, 
    payback_period, 
    wacc,
    monte_carlo_dcf,
    plot_cashflow,
    tabulate_cashflow,
    plot_monte_carlo_distribution,
    plot_monte_carlo_paths,
    generate_cashflow_scenario,
)

class TestDCFMethods(unittest.TestCase):

    def setUp(self):
        self.cashflows = [-2000, 500, 500, 500, 500, 500, 500]
        self.discount_rate = 0.1
        self.expected_discounted = [cf / (1+self.discount_rate)**i for i, cf in enumerate(self.cashflows)]
        self.expected_npv = sum(self.expected_discounted)
        self.expected_payback_period = 5.3706

    def test_discounted(self):
        result = discounted(self.cashflows, self.discount_rate)
        for dcf1, dcf2 in zip(self.expected_discounted, result):
            self.assertAlmostEqual(dcf1, dcf2, places=4)

    def test_npv(self):
        result = npv(self.cashflows, self.discount_rate)
        self.assertAlmostEqual(result, self.expected_npv, places=4)
        
    def test_irr(self):
        result = irr(self.cashflows)
        npv_irr = npv(self.cashflows, result) 
        self.assertAlmostEqual(npv_irr, 0, places=4) # npv using irr as discount rate should by definition be zero

    def test_payback_period_inf(self):
        cashflows_inf = [-2000, 500, 500, 500, 500, 500]
        result = payback_period(cashflows_inf, self.discount_rate)
        self.assertEqual(result, float("inf"))

    def test_payback_period(self):
        result = payback_period(self.cashflows, self.discount_rate)
        self.assertAlmostEqual(result, self.expected_payback_period, places=4)

    def test_wacc(self):
        result = wacc(equity=600, debt=400, cost_equity=0.1, cost_debt=0.05, tax_rate=0.2)
        self.assertAlmostEqual(result, 0.076, places=4)

    def test_monte_carlo_dcf_shape(self):
        npvs = monte_carlo_dcf(
            initial_cashflow=100,
            growth=0.05,
            std_growth=0.01,
            discount_rate=0.08,
            forecast_time=5,
            trials=100
        )
        self.assertIsInstance(npvs, list)
        self.assertEqual(len(npvs), 100)
        self.assertTrue(all(isinstance(x, float) for x in npvs))

    def test_monte_carlo_paths_output(self):
        npvs, paths = monte_carlo_dcf(
            initial_cashflow=100,
            growth=0.05,
            std_growth=0.01,
            discount_rate=0.08,
            forecast_time=5,
            trials=50,
            return_paths=True
        )
        self.assertEqual(len(npvs), 50)
        self.assertEqual(len(paths), 50)
        self.assertEqual(len(paths[0]), 5)

    def test_plot_cashflow_runs(self):
        try:
            plot_cashflow(self.cashflows)
        except Exception as e:
            self.fail(f"plot_cashflow raised an exception: {e}")

    def test_tabulate_cashflow_runs(self):
        try:
            tabulate_cashflow(self.cashflows, self.discount_rate)
        except Exception as e:
            self.fail(f"tabulate_cashflow raised an exception: {e}")

    def test_plot_monte_carlo_distribution_runs(self):
        npvs = monte_carlo_dcf(
            initial_cashflow=100,
            growth=0.05,
            std_growth=0.01,
            discount_rate=0.08,
            forecast_time=5,
            trials=100
        )
        try:
            plot_monte_carlo_distribution(npvs)
        except Exception as e:
            self.fail(f"plot_monte_carlo_distribution raised an exception: {e}")

    def test_plot_monte_carlo_paths_runs(self):
        npvs, paths = monte_carlo_dcf(
            initial_cashflow=100,
            growth=0.05,
            std_growth=0.01,
            discount_rate=0.08,
            forecast_time=5,
            trials=50,
            return_paths=True
        )
        try:
            plot_monte_carlo_paths(paths)
        except Exception as e:
            self.fail(f"plot_monte_carlo_paths raised an exception: {e}")

    def test_generate_cashflow_scenario(self):
        result = generate_cashflow_scenario(100,0.1,3)
        expected = [100.0, 110.0, 121.0, 133.1]
        self.assertEqual(len(result), 4)
        for r, e in zip(result, expected):
            self.assertAlmostEqual(r, e, places=4)

if __name__ == "__main__":
    unittest.main()