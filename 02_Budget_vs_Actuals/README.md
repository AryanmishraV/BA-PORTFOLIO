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

- Net overspend of ₹28.8L (2.5% over budget); 6 of 7 departments are over, Finance is 1.4% under
- Marketing has the largest overspend (₹9.5L, 5.7%); no department exceeds 10%
- Travel accounts for ₹13.0L, about 45% of the net overspend
- 86 of 420 line items are more than 20% over budget, so department totals hide large individual overruns

## 💡 Recommendations

- Start cost control with Travel and Marketing
- Review line items more than 20% over budget every month
- Alert at line-item level, not only on department totals

---

## 📁 Structure

```
02_Budget_vs_Actuals/
├── data/budget_actuals.csv     # 420 records
├── sql/queries.sql             # 10 queries: variance, risk flags, cumulative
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

*Dataset generated for educational and portfolio purposes.*
