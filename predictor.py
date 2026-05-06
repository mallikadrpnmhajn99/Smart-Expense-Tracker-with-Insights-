"""
Expense Predictor Module
Forecasts future expenses using statistical methods (linear regression, moving averages).
"""

import pandas as pd
import numpy as np
from datetime import date
from modules.utils import colored


class ExpensePredictor:
    def __init__(self, tracker):
        self.tracker = tracker

    def _get_monthly_data(self) -> pd.DataFrame:
        df = self.tracker.df.copy()
        if df.empty:
            return df
        df["date"] = pd.to_datetime(df["date"])
        df["month"] = df["date"].dt.to_period("M")
        return df

    def _linear_regression(self, x: np.ndarray, y: np.ndarray):
        """Simple linear regression: y = mx + b"""
        n = len(x)
        if n < 2:
            return 0, y.mean() if len(y) > 0 else 0
        m = (n * np.sum(x * y) - np.sum(x) * np.sum(y)) / (n * np.sum(x ** 2) - np.sum(x) ** 2 + 1e-9)
        b = (np.sum(y) - m * np.sum(x)) / n
        return m, b

    def predict_next_month(self):
        df = self._get_monthly_data()
        if df.empty:
            print(colored("  No data available for prediction.", "yellow"))
            return

        monthly = df.groupby("month")["amount"].sum().reset_index()
        monthly.columns = ["month", "total"]

        if len(monthly) < 2:
            avg = monthly["total"].mean()
            print(colored(f"\n  Predicted next month: ₹{avg:,.2f} (based on 1 month of data)", "cyan"))
            return

        x = np.arange(len(monthly))
        y = monthly["total"].values

        m, b = self._linear_regression(x, y)
        next_pred = m * len(monthly) + b
        next_pred = max(next_pred, 0)

        # Moving averages
        ma3 = y[-3:].mean() if len(y) >= 3 else y.mean()
        weighted = np.average(y[-4:], weights=range(1, min(5, len(y) + 1))) if len(y) >= 2 else y.mean()
        ensemble = (next_pred + ma3 + weighted) / 3

        current_month_data = df[df["month"] == pd.Period(date.today(), "M")]
        this_month_so_far = current_month_data["amount"].sum()
        avg_monthly = y.mean()
        trend = "↑ Rising" if m > 50 else ("↓ Falling" if m < -50 else "→ Stable")

        print(colored(f"\n  {'NEXT MONTH SPENDING FORECAST':^55}", "yellow"))
        print(colored("  " + "─" * 55, "yellow"))
        print(f"  Linear Regression Forecast  : ₹{next_pred:>10,.2f}")
        print(f"  3-Month Moving Average      : ₹{ma3:>10,.2f}")
        print(f"  Weighted Average (recent)   : ₹{weighted:>10,.2f}")
        print(colored(f"  ★ Ensemble Prediction        : ₹{ensemble:>10,.2f}", "cyan"))
        print(colored("  " + "─" * 55, "yellow"))
        print(f"  Historical Average          : ₹{avg_monthly:>10,.2f}")
        print(f"  This Month So Far           : ₹{this_month_so_far:>10,.2f}")
        print(f"  Spending Trend              :   {trend}")
        print(f"  Months of Data Used         : {len(monthly):>10}")

        change_pct = ((ensemble - avg_monthly) / avg_monthly * 100) if avg_monthly > 0 else 0
        if change_pct > 10:
            print(colored(f"\n  ⚠ Spending is predicted to increase by {change_pct:.1f}%!", "red"))
        elif change_pct < -10:
            print(colored(f"\n  ✓ Spending is predicted to decrease by {abs(change_pct):.1f}%!", "green"))
        else:
            print(colored(f"\n  ✓ Spending looks fairly stable ({change_pct:+.1f}% change).", "green"))

    def predict_by_category(self):
        df = self._get_monthly_data()
        if df.empty:
            print(colored("  No data available.", "yellow"))
            return

        all_months = df["month"].unique()
        categories = df["category"].unique()

        print(colored(f"\n  {'CATEGORY-WISE FORECAST (Next Month)':^60}", "yellow"))
        print(colored("  " + "─" * 60, "yellow"))
        print(colored(f"  {'Category':<16} {'Avg/Month':>12} {'Predicted':>12} {'Trend':>10}", "cyan"))
        print(colored("  " + "─" * 60, "cyan"))

        total_pred = 0
        for cat in sorted(categories):
            cat_monthly = df[df["category"] == cat].groupby("month")["amount"].sum()
            cat_monthly = cat_monthly.reindex(all_months, fill_value=0)

            y = cat_monthly.values
            x = np.arange(len(y))
            avg = y.mean()

            if len(y) >= 2:
                m, b = self._linear_regression(x, y)
                pred = max(m * len(y) + b, 0)
            else:
                m, pred = 0, avg

            trend_icon = "↑" if m > 20 else ("↓" if m < -20 else "→")
            total_pred += pred
            print(f"  {cat:<16} ₹{avg:>10,.2f} ₹{pred:>10,.2f} {trend_icon:>10}")

        print(colored("  " + "─" * 60, "cyan"))
        print(colored(f"  {'TOTAL':<16} {'':>12} ₹{total_pred:>10,.2f}", "yellow"))

    def budget_recommendation(self):
        df = self._get_monthly_data()
        if df.empty:
            print(colored("  No data available.", "yellow"))
            return

        monthly = df.groupby("month")["amount"].sum()
        avg_monthly = monthly.mean()
        max_monthly = monthly.max()
        std_monthly = monthly.std() if len(monthly) > 1 else avg_monthly * 0.1

        # Budget recommendations based on 50/30/20 rule
        cat_avg = df.groupby("category")["amount"].sum() / len(monthly.index)
        food_avg = cat_avg.get("Food", 0)
        transport_avg = cat_avg.get("Transport", 0)

        recommended_budget = avg_monthly * 1.05  # 5% buffer
        safe_budget = avg_monthly + std_monthly   # 1 std dev buffer

        print(colored(f"\n  {'BUDGET RECOMMENDATION':^55}", "yellow"))
        print(colored("  " + "─" * 55, "yellow"))
        print(f"  Avg Monthly Spending     : ₹{avg_monthly:>10,.2f}")
        print(f"  Peak Month               : ₹{max_monthly:>10,.2f}")
        print(f"  Spending Variability (σ) : ₹{std_monthly:>10,.2f}")
        print(colored("  " + "─" * 55, "yellow"))
        print(colored(f"  Recommended Budget       : ₹{recommended_budget:>10,.2f} (avg + 5%)", "cyan"))
        print(colored(f"  Safe Budget              : ₹{safe_budget:>10,.2f} (avg + 1σ)", "green"))

        print(colored(f"\n  {'SUGGESTED ALLOCATION (50/30/20 Rule)':^55}", "yellow"))
        print(colored("  " + "─" * 55, "yellow"))
        needs = recommended_budget * 0.50
        wants = recommended_budget * 0.30
        savings = recommended_budget * 0.20
        print(f"  Needs (Food, Bills, Health) : ₹{needs:>8,.2f}  (50%)")
        print(f"  Wants (Shopping, Entertain) : ₹{wants:>8,.2f}  (30%)")
        print(f"  Savings / Emergency Fund    : ₹{savings:>8,.2f}  (20%)")

        if food_avg > needs * 0.5:
            print(colored(f"\n  ⚠ Food expenses (₹{food_avg:,.0f}/mo) are consuming a large share.", "red"))
        if transport_avg > needs * 0.3:
            print(colored(f"  ⚠ Transport (₹{transport_avg:,.0f}/mo) seems high — consider carpooling.", "red"))
