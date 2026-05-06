# 💰 Smart Expense Tracker with Insights

A feature-rich **CLI application** built with Python, Pandas, and Matplotlib to help you record, categorize, analyze, and predict your daily personal expenses.

---

## 🚀 Features

| Feature | Description |
|---|---|
| **Expense CRUD** | Add, view, filter, and delete expenses with ease |
| **Categorization** | 7 built-in categories: Food, Transport, Shopping, Entertainment, Health, Bills, Other |
| **Data Persistence** | All data stored in CSV format using Pandas |
| **Summary Stats** | Total spend, daily average, per-category breakdown with ASCII bar chart |
| **Visual Charts** | 4 Matplotlib charts: Pie, Line trend, Bar comparison, Full dashboard |
| **Spending Prediction** | Linear regression + moving average ensemble forecast |
| **Category Forecast** | Per-category next-month prediction with trend arrows |
| **Budget Recommendation** | 50/30/20 rule-based smart budget advisor |
| **Sample Data** | One-click realistic demo data loader (3 months of data) |

---

## 📁 Project Structure

```
expense-tracker/
│
├── main.py                  # CLI entry point
├── requirements.txt
├── README.md
│
├── modules/
│   ├── tracker.py           # Core CRUD & data persistence (Pandas)
│   ├── visualizer.py        # Chart generation (Matplotlib)
│   ├── predictor.py         # Spending forecast (Linear Regression)
│   └── utils.py             # CLI formatting & color output
│
├── data/
│   └── expenses.csv         # Auto-created on first run
│
└── charts/                  # Auto-created; saved chart images
    ├── category_pie.png
    ├── daily_trend.png
    ├── monthly_comparison.png
    └── full_report.png
```

---

## 🛠️ Installation & Setup

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/expense-tracker.git
cd expense-tracker

# 2. Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python main.py
```

**Requirements:** Python 3.8+

---

## 📸 Screenshots

### Main Menu
```
  ╔══════════════════════════════════════════════════════╗
  ║      💰  SMART EXPENSE TRACKER WITH INSIGHTS  💰     ║
  ║         Track ▸ Analyze ▸ Predict ▸ Save             ║
  ╚══════════════════════════════════════════════════════╝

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
  └─────────────────────────────────────────────────┘
```

### Summary Output
```
  OVERALL SUMMARY
  ──────────────────────────────────────────────────
  Total Expenses        :     ₹38,420.00
  Total Transactions    :             42
  Avg Daily Spending    :        ₹427.00
  This Month Spending   :      ₹8,130.00

  SPENDING BY CATEGORY
  ──────────────────────────────────────────────────
  Food            ₹ 12,400.00   32.3%  ██████████
  Bills           ₹  8,200.00   21.3%  ███████
  Shopping        ₹  7,100.00   18.5%  ██████
  Health          ₹  4,800.00   12.5%  ████
  Transport       ₹  3,200.00    8.3%  ██
  Entertainment   ₹  1,800.00    4.7%  █
  Other           ₹    920.00    2.4%
```

### Prediction Output
```
  NEXT MONTH SPENDING FORECAST
  ───────────────────────────────────────────────────────
  Linear Regression Forecast  :    ₹13,240.00
  3-Month Moving Average      :    ₹12,800.00
  Weighted Average (recent)   :    ₹13,120.00
  ★ Ensemble Prediction        :    ₹13,053.00
```

---

## 🧠 How the Prediction Works

The prediction module uses an **ensemble of 3 methods**:

1. **Linear Regression** — Fits a trend line through monthly totals and extrapolates to the next month
2. **3-Month Moving Average** — Average of the last 3 months (smooths out spikes)
3. **Weighted Moving Average** — Recent months weighted more heavily

**Final Prediction** = Average of all 3 → reduces overfitting to any single method.

---

## 📊 Charts Generated

| Chart | File | Description |
|---|---|---|
| Category Pie | `category_pie.png` | Donut chart of spending distribution |
| Daily Trend | `daily_trend.png` | Line chart with 7-day rolling average |
| Monthly Comparison | `monthly_comparison.png` | Grouped bar chart by month & category |
| Full Report | `full_report.png` | 4-panel dashboard combining all charts |

---

## 🔧 Tech Stack

- **Python 3.8+** — Core language
- **Pandas** — Data storage, filtering, groupby aggregations
- **Matplotlib** — Chart generation with dark theme
- **NumPy** — Statistical calculations (regression, moving averages)
- **CSV** — Lightweight file-based persistence (no database needed)

---

## 💡 Future Improvements

- [ ] Export reports to PDF
- [ ] Email monthly summary
- [ ] Currency conversion support
- [ ] Budget alerts / threshold notifications
- [ ] Web dashboard with Flask/Streamlit

---

## 👨‍💻 Author

Built as a Python developer portfolio project demonstrating:
- CLI application design
- Data manipulation with Pandas
- Data visualization with Matplotlib
- Statistical prediction modeling
- Clean modular code architecture

---

## 📄 License

MIT License — feel free to fork and customize!
