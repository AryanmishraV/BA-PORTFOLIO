# 🔍 Revenue Leakage & Root Cause Analysis

**Domain:** Finance & Sales Reporting &nbsp;|&nbsp; **Stack:** Python · Pandas · SQL · Matplotlib

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-Window%20Functions-4479A1)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)

---

## 🎯 Business Problem

The revenue assurance team needed to quantify leakage across 7 categories, assess recovery effectiveness by detection method, and prioritise which leakage types to address first to maximise financial recovery.

---

## 📊 Dashboard Preview

**KPI Summary**

![KPI Dashboard](./visuals/kpi_dashboard.gif)

**Root Cause Breakdown**

![Leakage by Type](./visuals/leakage_by_type.gif)

**Monthly Trend**

![Monthly Trend](./visuals/monthly_trend.gif)

---

## 📈 Key Insights

- **Total leakage:** ₹2.25Cr across 1,500 incidents in FY2024. **₹75.8L** was recovered, leaving **₹1.49Cr** net.
- **Recovery rate: 33.7%.** The lowest is Billing Delay (29.8%) and the highest is Missed Renewal (39.6%).
- **Top root cause:** Unauthorized Discount, at 24.7% of the value lost. It is also the largest unrecovered amount (₹36.8L).
- **Detection method:** recovery is best when the leak is found through a Customer Complaint (38.1%) and weakest through Manager Review (31.2%). Audit (32.1%) and System Flag (33.5%) are within 1.5pp of each other.

## 💡 Recommendations

- Start with Unauthorized Discount: biggest value and the biggest unrecovered amount.
- Fix Billing Delay recovery, the weakest by rate.
- Find out why complaint-detected leaks recover better, then copy that process to the other channels.
- Add alerts for single incidents above ₹50K.

---

## 📁 Project Structure

```
03_Revenue_Leakage_Analysis/
├── data/leakage_data.csv          # 1,500 transactions across FY2024
├── sql/queries.sql                # SQL queries: CTEs, window functions, running SUM
├── analysis/analysis.py           # Root cause + recovery analysis (Pandas)
├── visuals/                       # KPI dashboard, type breakdown, monthly trend
└── report/
    ├── leakage_by_type.csv
    ├── leakage_by_region.csv
    └── monthly_leakage.csv
```

---

## 🔍 Analyses Performed

| Analysis | Method |
|---|---|
| Executive Summary (Loss / Recovery / Net) | Aggregation |
| Root Cause Breakdown by Leakage Type | GroupBy + share % |
| Regional Leakage Hotspot | Ranked regional view |
| Detection Method ROI | Recovery efficiency by source |
| Written Off vs Recoverable Split | Status-based filtering |
| Top 20 Largest Incidents | Ranked transaction view |
| Monthly Leakage Trend | Time-series aggregation |
| Cumulative Loss Tracking | SQL running SUM() OVER |

---

## 🚀 Run

```bash
pip install -r ../../requirements.txt
python analysis/analysis.py
```

---

## ⚠️ Limitations & Assumptions

- Production deployment would require ERP/CRM integration (SAP, Salesforce)
- Recovery timelines not modeled — instant recovery assumed at detection date
- Detection method classification is static, not predictive
- Recovery rates applied uniformly; real-world rates vary by leakage type and incident age

## 🔄 If This Were Production

- Live ingestion via ERP API with daily refresh
- Automated escalation alerts at configurable thresholds (e.g. ₹50K+ per incident)
- 30/60/90-day recovery probability scoring per leakage category
- Executive summary auto-emailed weekly

---

*Dataset is synthetic, generated for practice. Numbers in this README come from `tools/metrics.py`.*
