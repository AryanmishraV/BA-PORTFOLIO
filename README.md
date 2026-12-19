# 📊 Business Analyst Portfolio: Finance & Sales Reporting

**Saswat Mishra** · [LinkedIn](https://www.linkedin.com/in/saswat-mishra-91114b39b) · [GitHub](https://github.com/AryanmishraV) · Target roles: Business Analyst, Reporting Analyst, Data Analyst

![Portfolio summary](./banner.gif)

**Interactive 3D version:** [aryanmishrav.github.io/BA-PORTFOLIO](https://aryanmishrav.github.io/BA-PORTFOLIO/) (source in [`docs/`](docs/); needs GitHub Pages switched on for this repo)

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![SQL](https://img.shields.io/badge/SQL-CTEs%20%26%20Window%20Functions-4479A1?logo=postgresql&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-analysis-150458?logo=pandas&logoColor=white)
![CI](https://github.com/AryanmishraV/BA-PORTFOLIO/actions/workflows/ci.yml/badge.svg)

Five projects, each with data, SQL, a Python script, charts and report CSVs. **Every number below is computed by [`tools/metrics.py`](tools/metrics.py)**, and CI fails if a README drifts from the data.

> **The data is synthetic.** The datasets were generated for practice, so the findings show method, not real businesses.

## 🗂️ Projects

| # | Project | Headline result (computed) |
|---|---------|----------------------------|
| 01 | [Regional Sales Performance](./01_Regional_Sales_Analysis/) | 118.4% of target overall; every region above target (North lowest at 114.4%) |
| 02 | [Budget vs Actuals Variance](./02_Budget_vs_Actuals/) | +2.5% over budget; 147 of 420 lines over 10% |
| 03 | [Revenue Leakage & Root Cause](./03_Revenue_Leakage_Analysis/) ⭐ | ₹2.25Cr lost, 33.7% recovered; Unauthorized Discount is the top cause |
| 04 | [Customer RFM Segmentation](./04_RFM_Segmentation/) | 149 high-value customers at risk, 23% of revenue |
| 05 | [Sales Forecasting & Seasonality](./05_Sales_Forecasting/) | 6.0% annual growth; peak Jun, trough Jan; 6-month forecast ₹86.7L |

Related: [SQL FMCG analysis](https://github.com/AryanmishraV/sql-fmcg-sales-analysis) and [FMCG sales insights](https://github.com/AryanmishraV/FMCG-SALES-INSIGHTS-POWERBI) (a larger, 12,000-row retail dataset).

## 🔧 Tech stack

| Layer | Tools |
|---|---|
| Wrangling and analysis | Python, pandas, NumPy |
| Querying | SQL (CTEs, window functions, NTILE) |
| Charts | Matplotlib + Pillow (each `analysis.py` writes its charts; shared style in `chart_style.py`) |
| Reporting | CSV outputs, GitHub Pages site |

## 🚀 Reproduce everything

```bash
git clone https://github.com/AryanmishraV/BA-PORTFOLIO.git
cd BA-PORTFOLIO
pip install -r requirements.txt
python 03_Revenue_Leakage_Analysis/analysis/analysis.py   # any project
python tools/metrics.py        # every quoted number
python banner.py               # summary banner (charts are written by each analysis.py)
python tools/build_site.py     # docs/index.html
pytest -q                      # sanity checks + README-vs-data check
```

## 📂 Layout

```
project_folder/
├── data/       CSV dataset
├── sql/        analytical queries
├── analysis/   Python (pandas) script
├── visuals/    charts (PNG + animated GIF), written by analysis.py
└── report/     output CSVs
tools/          metrics, site builder, README check
chart_style.py  shared dark chart theme
banner.py       summary banner
docs/           3D landing page (GitHub Pages)
```

## 📌 About

B.Com (Marketing Management), Agurchand Manmull Jain College, University of Madras. PepsiCo India internship. Looking for Business Analyst, Reporting Analyst and Data Analyst roles.

Licensed under [MIT](LICENSE).
