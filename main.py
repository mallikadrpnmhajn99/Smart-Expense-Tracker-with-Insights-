#!/usr/bin/env python3
"""
Smart Expense Tracker with Insights
A CLI application to record, categorize, and analyze personal expenses.
"""

import sys
import os
from modules.tracker import ExpenseTracker
from modules.visualizer import ExpenseVisualizer
from modules.predictor import ExpensePredictor
from modules.utils import print_banner, print_menu, colored


def main():
    print_banner()
    tracker = ExpenseTracker()
    visualizer = ExpenseVisualizer(tracker)
    predictor = ExpensePredictor(tracker)

    while True:
        print_menu()
        choice = input(colored("\n➤ Enter your choice: ", "cyan")).strip()

        if choice == "1":
            print(colored("\n─── ADD EXPENSE ───────────────────────────", "yellow"))
            try:
                amount = float(input("  Amount (₹): "))
                print("  Categories: Food, Transport, Shopping, Entertainment, Health, Bills, Other")
                category = input("  Category: ").strip().title()
                description = input("  Description: ").strip()
                date_input = input("  Date (YYYY-MM-DD) [leave blank for today]: ").strip()
                date = date_input if date_input else None

                expense_id = tracker.add_expense(amount, category, description, date)
                print(colored(f"\n  ✓ Expense added successfully! (ID: {expense_id})", "green"))
            except ValueError:
                print(colored("  ✗ Invalid amount. Please enter a number.", "red"))

        elif choice == "2":
            print(colored("\n─── VIEW EXPENSES ─────────────────────────", "yellow"))
            print("  1. All expenses")
            print("  2. Filter by category")
            print("  3. Filter by date range")
            sub = input(colored("\n  ➤ Choice: ", "cyan")).strip()

            if sub == "1":
                tracker.display_expenses()
            elif sub == "2":
                cat = input("  Category: ").strip().title()
                tracker.display_expenses(category=cat)
            elif sub == "3":
                start = input("  Start date (YYYY-MM-DD): ").strip()
                end = input("  End date (YYYY-MM-DD): ").strip()
                tracker.display_expenses(start_date=start, end_date=end)

        elif choice == "3":
            print(colored("\n─── EXPENSE SUMMARY ───────────────────────", "yellow"))
            tracker.show_summary()

        elif choice == "4":
            print(colored("\n─── VISUAL INSIGHTS ───────────────────────", "yellow"))
            print("  1. Spending by category (Pie chart)")
            print("  2. Daily spending trend (Line chart)")
            print("  3. Monthly comparison (Bar chart)")
            print("  4. Generate full report (All charts)")
            sub = input(colored("\n  ➤ Choice: ", "cyan")).strip()

            if sub == "1":
                path = visualizer.plot_category_pie()
                print(colored(f"\n  ✓ Chart saved: {path}", "green"))
            elif sub == "2":
                path = visualizer.plot_daily_trend()
                print(colored(f"\n  ✓ Chart saved: {path}", "green"))
            elif sub == "3":
                path = visualizer.plot_monthly_comparison()
                print(colored(f"\n  ✓ Chart saved: {path}", "green"))
            elif sub == "4":
                paths = visualizer.generate_full_report()
                print(colored(f"\n  ✓ Full report generated! Charts saved in: charts/", "green"))
                for p in paths:
                    print(colored(f"    → {p}", "green"))

        elif choice == "5":
            print(colored("\n─── SPENDING PREDICTIONS ──────────────────", "yellow"))
            print("  1. Predict next month's spending")
            print("  2. Category-wise forecast")
            print("  3. Budget recommendation")
            sub = input(colored("\n  ➤ Choice: ", "cyan")).strip()

            if sub == "1":
                predictor.predict_next_month()
            elif sub == "2":
                predictor.predict_by_category()
            elif sub == "3":
                predictor.budget_recommendation()

        elif choice == "6":
            print(colored("\n─── DELETE EXPENSE ────────────────────────", "yellow"))
            tracker.display_expenses()
            try:
                exp_id = int(input(colored("\n  Enter Expense ID to delete: ", "cyan")))
                if tracker.delete_expense(exp_id):
                    print(colored(f"  ✓ Expense #{exp_id} deleted.", "green"))
                else:
                    print(colored(f"  ✗ Expense #{exp_id} not found.", "red"))
            except ValueError:
                print(colored("  ✗ Invalid ID.", "red"))

        elif choice == "7":
            print(colored("\n─── LOAD SAMPLE DATA ──────────────────────", "yellow"))
            tracker.load_sample_data()
            print(colored("  ✓ Sample data loaded! You can now explore all features.", "green"))

        elif choice == "0":
            print(colored("\n  Goodbye! Track your expenses consistently. 💰\n", "yellow"))
            sys.exit(0)

        else:
            print(colored("  ✗ Invalid choice. Please try again.", "red"))

        input(colored("\n  Press Enter to continue...", "magenta"))
        os.system("clear" if os.name == "posix" else "cls")
        print_banner()


if __name__ == "__main__":
    main()
