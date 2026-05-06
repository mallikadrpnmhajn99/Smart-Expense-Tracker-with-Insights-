"""
Utility functions for CLI formatting and display.
"""

COLORS = {
    "red":     "\033[91m",
    "green":   "\033[92m",
    "yellow":  "\033[93m",
    "blue":    "\033[94m",
    "magenta": "\033[95m",
    "cyan":    "\033[96m",
    "white":   "\033[97m",
    "reset":   "\033[0m",
    "bold":    "\033[1m",
}


def colored(text: str, color: str) -> str:
    return f"{COLORS.get(color, '')}{text}{COLORS['reset']}"


def print_banner():
    banner = r"""
  ╔══════════════════════════════════════════════════════╗
  ║      💰  SMART EXPENSE TRACKER WITH INSIGHTS  💰     ║
  ║         Track ▸ Analyze ▸ Predict ▸ Save             ║
  ╚══════════════════════════════════════════════════════╝
"""
    print(colored(banner, "cyan"))


def print_menu():
    menu = """
  ┌─────────────────────────────────────────────────┐
  │                   MAIN MENU                     │
  ├─────────────────────────────────────────────────┤
  │  1  ›  Add Expense                              │
  │  2  ›  View Expenses                            │
  │  3  ›  Summary & Statistics                     │
  │  4  ›  Visual Charts & Insights                 │
  │  5  ›  Spending Predictions                     │
  │  6  ›  Delete Expense                           │
  │  7  ›  Load Sample Data (Demo)                  │
  │  0  ›  Exit                                     │
  └─────────────────────────────────────────────────┘"""
    print(colored(menu, "yellow"))
