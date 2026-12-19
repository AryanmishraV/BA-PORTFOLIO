# 📉 Budget vs Actuals Variance Report

**Domain:** Finance Reporting &nbsp;|&nbsp; **Stack:** Python · Pandas · SQL · Matplotlib

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-Window%20Functions-4479A1)

---

## 🎯 Business Problem

The finance team needed a structured variance report to identify which departments were consistently overspending, flag high-risk budget lines, and surface patterns for the next planning cycle.

---

## 📊 Dashboard Preview

![Department Variance](./visuals/dept_variance.gif)

---

## 📈 Key Insights

- Spend ran **+2.5%** over budget overall (₹11.63Cr actual against ₹11.34Cr budget).
- **6 of 7 departments** overspent. Marketing is worst at **+5.7%**; Finance is the only department under budget (-1.4%).
- At line level, **147 of 420 budget lines (35%)** ran more than 10% over, even though department totals look mild. Departments hide the overruns.
- Q1 was the worst quarter (+3.7%) and Q4 the best (+1.2%). There is no Q4 overspend pattern in this data.
- Travel accounts for ₹13.0L, about 45% of the net overspend of ₹28.8L.
- **86 lines** are more than 20% over budget.

## 💡 Recommendations

- Report variance by budget line, not only by department, since 35% of lines breach 10%.
- Review lines more than 20% over budget every month.
- Add a pre-approval step for lines trending past 10% over.
- Review Travel and Marketing budgets first.

---

## 📁 Structure

```
02_Budget_vs_Actuals/
├── data/budget_actuals.csv     # 420 records
├── sql/queries.sql             # SQL queries: variance, risk flags, cumulative
├── analysis/analysis.py        # Python variance analysis
├── visuals/                    # Department variance chart
└── report/
    ├── dept_variance.csv
    ├── monthly_variance.csv
    └── high_risk_flags.csv
```

## 🚀 Run

```bash
pip install -r ../../requirements.txt
python analysis/analysis.py
```

---

*Dataset is synthetic, generated for practice. Numbers in this README come from `tools/metrics.py`.*
