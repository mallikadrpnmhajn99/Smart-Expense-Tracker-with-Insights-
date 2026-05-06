"""
Expense Visualizer Module
Generates charts and visual reports using Matplotlib.
"""

import os
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.patches import FancyBboxPatch
import numpy as np
from datetime import date
from modules.utils import colored


CHART_DIR = "charts"
PALETTE = ["#FF6B6B", "#4ECDC4", "#45B7D1", "#96CEB4", "#FFEAA7", "#DDA0DD", "#98D8C8"]


class ExpenseVisualizer:
    def __init__(self, tracker):
        self.tracker = tracker
        os.makedirs(CHART_DIR, exist_ok=True)
        plt.style.use("dark_background")

    def _get_df(self) -> pd.DataFrame:
        df = self.tracker.df.copy()
        if df.empty:
            return df
        df["date"] = pd.to_datetime(df["date"])
        return df

    def plot_category_pie(self) -> str:
        df = self._get_df()
        if df.empty:
            print(colored("  No data available.", "yellow"))
            return ""

        cat_totals = df.groupby("category")["amount"].sum().sort_values(ascending=False)

        fig, ax = plt.subplots(figsize=(9, 7), facecolor="#0D1117")
        ax.set_facecolor("#0D1117")

        wedges, texts, autotexts = ax.pie(
            cat_totals.values,
            labels=cat_totals.index,
            autopct="%1.1f%%",
            colors=PALETTE[:len(cat_totals)],
            startangle=140,
            pctdistance=0.82,
            wedgeprops=dict(width=0.6, edgecolor="#0D1117", linewidth=3)
        )

        for text in texts:
            text.set_color("white")
            text.set_fontsize(11)
        for autotext in autotexts:
            autotext.set_color("white")
            autotext.set_fontweight("bold")

        ax.set_title("Spending by Category", color="white", fontsize=16, fontweight="bold", pad=20)

        # Add total in center
        total = df["amount"].sum()
        ax.text(0, 0, f"₹{total:,.0f}\nTotal", ha="center", va="center",
                fontsize=13, color="white", fontweight="bold")

        plt.tight_layout()
        path = os.path.join(CHART_DIR, "category_pie.png")
        plt.savefig(path, dpi=150, bbox_inches="tight", facecolor="#0D1117")
        plt.close()
        print(colored(f"  Chart saved: {path}", "green"))
        return path

    def plot_daily_trend(self) -> str:
        df = self._get_df()
        if df.empty:
            print(colored("  No data available.", "yellow"))
            return ""

        daily = df.groupby(df["date"].dt.date)["amount"].sum().reset_index()
        daily.columns = ["date", "amount"]
        daily = daily.sort_values("date")
        daily["rolling_avg"] = daily["amount"].rolling(window=7, min_periods=1).mean()

        fig, ax = plt.subplots(figsize=(12, 5), facecolor="#0D1117")
        ax.set_facecolor("#0D1117")

        ax.fill_between(range(len(daily)), daily["amount"], alpha=0.3, color="#4ECDC4")
        ax.plot(range(len(daily)), daily["amount"], color="#4ECDC4", linewidth=1.5, label="Daily Spending", marker="o", markersize=3)
        ax.plot(range(len(daily)), daily["rolling_avg"], color="#FF6B6B", linewidth=2.5, linestyle="--", label="7-Day Avg")

        ax.set_xticks(range(0, len(daily), max(1, len(daily) // 10)))
        ax.set_xticklabels([str(daily["date"].iloc[i]) for i in range(0, len(daily), max(1, len(daily) // 10))],
                           rotation=30, ha="right", color="gray", fontsize=9)
        ax.tick_params(axis="y", colors="gray")

        ax.set_title("Daily Spending Trend", color="white", fontsize=16, fontweight="bold", pad=15)
        ax.set_ylabel("Amount (₹)", color="gray")
        ax.legend(framealpha=0.2, labelcolor="white")
        ax.grid(axis="y", alpha=0.1, color="white")
        ax.spines[["top", "right", "left", "bottom"]].set_visible(False)

        plt.tight_layout()
        path = os.path.join(CHART_DIR, "daily_trend.png")
        plt.savefig(path, dpi=150, bbox_inches="tight", facecolor="#0D1117")
        plt.close()
        return path

    def plot_monthly_comparison(self) -> str:
        df = self._get_df()
        if df.empty:
            print(colored("  No data available.", "yellow"))
            return ""

        df["month"] = df["date"].dt.to_period("M")
        monthly = df.groupby(["month", "category"])["amount"].sum().unstack(fill_value=0)
        monthly.index = monthly.index.astype(str)

        fig, ax = plt.subplots(figsize=(12, 6), facecolor="#0D1117")
        ax.set_facecolor("#0D1117")

        x = np.arange(len(monthly.index))
        width = 0.8 / len(monthly.columns)

        for i, (cat, color) in enumerate(zip(monthly.columns, PALETTE)):
            offset = (i - len(monthly.columns) / 2 + 0.5) * width
            bars = ax.bar(x + offset, monthly[cat], width * 0.9, label=cat, color=color, alpha=0.85)

        ax.set_xticks(x)
        ax.set_xticklabels(monthly.index, color="gray", rotation=15)
        ax.tick_params(axis="y", colors="gray")
        ax.set_title("Monthly Category Comparison", color="white", fontsize=16, fontweight="bold", pad=15)
        ax.set_ylabel("Amount (₹)", color="gray")
        ax.legend(framealpha=0.2, labelcolor="white", loc="upper left", fontsize=9)
        ax.grid(axis="y", alpha=0.1, color="white")
        ax.spines[["top", "right", "left", "bottom"]].set_visible(False)

        plt.tight_layout()
        path = os.path.join(CHART_DIR, "monthly_comparison.png")
        plt.savefig(path, dpi=150, bbox_inches="tight", facecolor="#0D1117")
        plt.close()
        return path

    def generate_full_report(self) -> list:
        """Generate a comprehensive 4-panel dashboard."""
        df = self._get_df()
        if df.empty:
            print(colored("  No data available.", "yellow"))
            return []

        fig = plt.figure(figsize=(16, 12), facecolor="#0D1117")
        fig.suptitle("💰 Smart Expense Tracker — Full Report", color="white",
                     fontsize=20, fontweight="bold", y=0.98)

        gs = gridspec.GridSpec(2, 2, figure=fig, hspace=0.4, wspace=0.35)

        # 1. Category pie
        ax1 = fig.add_subplot(gs[0, 0])
        ax1.set_facecolor("#161B22")
        cat_totals = df.groupby("category")["amount"].sum().sort_values(ascending=False)
        wedges, texts, autotexts = ax1.pie(
            cat_totals.values, labels=cat_totals.index, autopct="%1.0f%%",
            colors=PALETTE[:len(cat_totals)], startangle=140,
            wedgeprops=dict(width=0.55, edgecolor="#0D1117", linewidth=2), pctdistance=0.8
        )
        for t in texts: t.set_color("white"); t.set_fontsize(9)
        for t in autotexts: t.set_color("white"); t.set_fontsize(8)
        ax1.text(0, 0, f"₹{df['amount'].sum():,.0f}", ha="center", va="center",
                 fontsize=11, color="white", fontweight="bold")
        ax1.set_title("By Category", color="#4ECDC4", fontsize=13, fontweight="bold")

        # 2. Daily trend
        ax2 = fig.add_subplot(gs[0, 1])
        ax2.set_facecolor("#161B22")
        daily = df.groupby(df["date"].dt.date)["amount"].sum().reset_index()
        daily.columns = ["date", "amount"]
        daily = daily.sort_values("date")
        daily["rolling"] = daily["amount"].rolling(7, min_periods=1).mean()
        ax2.fill_between(range(len(daily)), daily["amount"].astype(float).values, alpha=0.25, color="#4ECDC4")
        ax2.plot(range(len(daily)), daily["amount"].astype(float).values, color="#4ECDC4", linewidth=1, label="Daily")
        ax2.plot(range(len(daily)), daily["rolling"].astype(float).values, color="#FF6B6B", linewidth=2, linestyle="--", label="7-Day Avg")
        ax2.set_title("Daily Trend", color="#4ECDC4", fontsize=13, fontweight="bold")
        ax2.tick_params(colors="gray", labelsize=8)
        ax2.legend(fontsize=8, framealpha=0.1, labelcolor="white")
        ax2.spines[["top", "right", "left", "bottom"]].set_visible(False)
        ax2.grid(axis="y", alpha=0.1)

        # 3. Monthly bar
        ax3 = fig.add_subplot(gs[1, 0])
        ax3.set_facecolor("#161B22")
        df["month"] = df["date"].dt.to_period("M")
        monthly_total = df.groupby("month")["amount"].sum()
        months = [str(m) for m in monthly_total.index]
        bars = ax3.bar(months, monthly_total.values, color=PALETTE[:len(months)], alpha=0.85, edgecolor="#0D1117")
        for bar, val in zip(bars, monthly_total.values):
            ax3.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 50,
                     f"₹{val:,.0f}", ha="center", va="bottom", color="white", fontsize=8)
        ax3.set_title("Monthly Total", color="#4ECDC4", fontsize=13, fontweight="bold")
        ax3.tick_params(colors="gray", labelsize=8)
        ax3.spines[["top", "right", "left", "bottom"]].set_visible(False)
        ax3.grid(axis="y", alpha=0.1)

        # 4. Top 5 categories horizontal bar
        ax4 = fig.add_subplot(gs[1, 1])
        ax4.set_facecolor("#161B22")
        top_cats = df.groupby("category")["amount"].sum().sort_values()
        ax4.barh(top_cats.index, top_cats.values, color=PALETTE[:len(top_cats)], alpha=0.85)
        for i, (cat, val) in enumerate(zip(top_cats.index, top_cats.values)):
            ax4.text(val + 50, i, f"₹{val:,.0f}", va="center", color="white", fontsize=8)
        ax4.set_title("Category Breakdown", color="#4ECDC4", fontsize=13, fontweight="bold")
        ax4.tick_params(colors="gray", labelsize=9)
        ax4.spines[["top", "right", "left", "bottom"]].set_visible(False)
        ax4.grid(axis="x", alpha=0.1)

        path = os.path.join(CHART_DIR, "full_report.png")
        plt.savefig(path, dpi=150, bbox_inches="tight", facecolor="#0D1117")
        plt.close()

        individual_paths = [
            self.plot_category_pie(),
            self.plot_daily_trend(),
            self.plot_monthly_comparison(),
        ]
        return [path] + [p for p in individual_paths if p]
