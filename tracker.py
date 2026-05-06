"""
Expense Tracker Core Module
Handles CRUD operations and data persistence using CSV/Pandas.
"""

import os
import pandas as pd
from datetime import datetime, date
from modules.utils import colored


DATA_FILE = "data/expenses.csv"
COLUMNS = ["id", "date", "amount", "category", "description", "created_at"]

VALID_CATEGORIES = [
    "Food", "Transport", "Shopping", "Entertainment",
    "Health", "Bills", "Other"
]


class ExpenseTracker:
    def __init__(self):
        os.makedirs("data", exist_ok=True)
        os.makedirs("charts", exist_ok=True)
        self.df = self._load_data()

    def _load_data(self) -> pd.DataFrame:
        if os.path.exists(DATA_FILE):
            df = pd.read_csv(DATA_FILE, parse_dates=["date", "created_at"])
            return df
        return pd.DataFrame(columns=COLUMNS)

    def _save_data(self):
        self.df.to_csv(DATA_FILE, index=False)

    def _next_id(self) -> int:
        if self.df.empty:
            return 1
        return int(self.df["id"].max()) + 1

    def add_expense(self, amount: float, category: str, description: str, date_str: str = None) -> int:
        if category not in VALID_CATEGORIES:
            category = "Other"

        expense_date = date.today() if not date_str else datetime.strptime(date_str, "%Y-%m-%d").date()
        new_id = self._next_id()

        new_row = {
            "id": new_id,
            "date": pd.Timestamp(expense_date),
            "amount": round(amount, 2),
            "category": category,
            "description": description,
            "created_at": pd.Timestamp(datetime.now())
        }

        self.df = pd.concat([self.df, pd.DataFrame([new_row])], ignore_index=True)
        self._save_data()
        return new_id

    def delete_expense(self, expense_id: int) -> bool:
        if expense_id not in self.df["id"].values:
            return False
        self.df = self.df[self.df["id"] != expense_id].reset_index(drop=True)
        self._save_data()
        return True

    def get_expenses(self, category: str = None, start_date: str = None, end_date: str = None) -> pd.DataFrame:
        df = self.df.copy()
        if df.empty:
            return df

        df["date"] = pd.to_datetime(df["date"])

        if category:
            df = df[df["category"].str.lower() == category.lower()]
        if start_date:
            df = df[df["date"] >= pd.Timestamp(start_date)]
        if end_date:
            df = df[df["date"] <= pd.Timestamp(end_date)]

        return df.sort_values("date", ascending=False)

    def display_expenses(self, category: str = None, start_date: str = None, end_date: str = None):
        df = self.get_expenses(category, start_date, end_date)

        if df.empty:
            print(colored("  No expenses found.", "yellow"))
            return

        print(colored(f"\n  {'ID':<5} {'Date':<12} {'Amount':>10} {'Category':<15} {'Description'}", "cyan"))
        print(colored("  " + "─" * 65, "cyan"))

        total = 0
        for _, row in df.iterrows():
            date_str = pd.Timestamp(row["date"]).strftime("%Y-%m-%d")
            amount_str = f"₹{row['amount']:,.2f}"
            print(f"  {int(row['id']):<5} {date_str:<12} {amount_str:>10} {row['category']:<15} {row['description']}")
            total += row["amount"]

        print(colored("  " + "─" * 65, "cyan"))
        print(colored(f"  {'TOTAL':>34} ₹{total:,.2f}", "yellow"))

    def show_summary(self):
        if self.df.empty:
            print(colored("  No data available. Add some expenses first!", "yellow"))
            return

        df = self.df.copy()
        df["date"] = pd.to_datetime(df["date"])
        df["month"] = df["date"].dt.to_period("M")

        total = df["amount"].sum()
        avg_daily = df.groupby(df["date"].dt.date)["amount"].sum().mean()
        max_expense = df.loc[df["amount"].idxmax()]
        current_month = df[df["month"] == pd.Period(date.today(), "M")]

        print(colored(f"\n  {'OVERALL SUMMARY':^50}", "yellow"))
        print(colored("  " + "─" * 50, "yellow"))
        print(f"  Total Expenses        : ₹{total:>12,.2f}")
        print(f"  Total Transactions    : {len(df):>12}")
        print(f"  Avg Daily Spending    : ₹{avg_daily:>12,.2f}")
        print(f"  This Month Spending   : ₹{current_month['amount'].sum():>12,.2f}")

        print(colored(f"\n  {'SPENDING BY CATEGORY':^50}", "yellow"))
        print(colored("  " + "─" * 50, "yellow"))
        cat_summary = df.groupby("category")["amount"].agg(["sum", "count", "mean"])
        cat_summary.columns = ["Total", "Transactions", "Average"]
        cat_summary = cat_summary.sort_values("Total", ascending=False)

        for cat, row in cat_summary.iterrows():
            pct = (row["Total"] / total) * 100
            bar = "█" * int(pct / 3)
            print(f"  {cat:<15} ₹{row['Total']:>10,.2f}  {pct:>5.1f}%  {bar}")

        print(colored(f"\n  LARGEST EXPENSE: ₹{max_expense['amount']:,.2f} — {max_expense['description']} ({max_expense['category']})", "red"))

    def load_sample_data(self):
        """Load realistic sample data for demonstration."""
        import random
        from datetime import timedelta

        sample_expenses = [
            # Food
            (450, "Food", "Lunch at office canteen"),
            (120, "Food", "Morning chai & snacks"),
            (890, "Food", "Dinner with family"),
            (55, "Food", "Grocery - vegetables"),
            (230, "Food", "Zomato order"),
            (310, "Food", "Weekend brunch"),
            (75, "Food", "Tea & biscuits"),
            (1200, "Food", "Monthly grocery shopping"),
            (450, "Food", "Pizza night"),
            (180, "Food", "Street food"),
            # Transport
            (150, "Transport", "Auto rickshaw to office"),
            (80, "Transport", "Bus pass recharge"),
            (420, "Transport", "Uber to airport"),
            (60, "Transport", "Local bus fare"),
            (200, "Transport", "Petrol refill"),
            (350, "Transport", "Ola cab - weekend"),
            # Shopping
            (1500, "Shopping", "New shirt from Myntra"),
            (3200, "Shopping", "Running shoes"),
            (800, "Shopping", "Books - Python & Data Science"),
            (450, "Shopping", "Household items"),
            (2100, "Shopping", "Festival clothes"),
            # Entertainment
            (300, "Entertainment", "Netflix subscription"),
            (250, "Entertainment", "Movie tickets x2"),
            (500, "Entertainment", "Weekend outing"),
            (199, "Entertainment", "Spotify premium"),
            (600, "Entertainment", "Cricket match tickets"),
            # Health
            (800, "Health", "Doctor consultation"),
            (450, "Health", "Medicine & vitamins"),
            (1200, "Health", "Gym monthly fee"),
            (300, "Health", "Dental checkup"),
            # Bills
            (1800, "Bills", "Electricity bill"),
            (999, "Bills", "Internet plan - monthly"),
            (500, "Bills", "Mobile recharge"),
            (2500, "Bills", "Rent contribution"),
            (400, "Bills", "Water & maintenance"),
            # Other
            (500, "Other", "Birthday gift for friend"),
            (200, "Other", "Donation"),
            (300, "Other", "Stationary"),
        ]

        today = date.today()
        for i, (amount, category, desc) in enumerate(sample_expenses):
            days_ago = random.randint(0, 89)
            expense_date = (today - timedelta(days=days_ago)).strftime("%Y-%m-%d")
            amount_varied = amount * random.uniform(0.85, 1.15)
            self.add_expense(round(amount_varied, 2), category, desc, expense_date)

        print(colored(f"  Loaded {len(sample_expenses)} sample expenses across last 3 months.", "green"))
