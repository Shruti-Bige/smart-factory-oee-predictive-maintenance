# 🏭 Smart Factory OEE & Predictive Maintenance Control Tower

An end-to-end **Industry 4.0 Analytics & Decision-Support Pipeline** built with **Python, SQL, Excel, and Power BI**. Designed to bridge shop-floor IoT telemetry with managerial financial decisions—identifying production bottlenecks, predicting CNC machine failures prior to breakdown, and quantifying Predictive Maintenance ROI in Euros.

---

## 🎯 Executive Summary & Business Impact
Manufacturing operations relying on **Reactive Maintenance** suffer severe unplanned downtime and shift overtime repair penalties. Analyzing 10,000 operational cycles across 12 CNC milling machines (3 production lines across Bovisa and Lecco over 3 shifts), this pipeline delivers:

* **Predictive Failure Scoring (Python):** Trained a class-balanced **Random Forest Classifier** (`ROC-AUC: 0.965`, `Precision: 92%`, `Recall: 65%`) using physics-engineered features (`temp_diff_k`, `mechanical_power_w`) to flag **258 high-risk telemetry alerts** ahead of failure.
* **OEE & Bottleneck Diagnostics (SQL):** Engineered a relational **SQLite Star Schema** (`dim_machines`, `dim_shifts`, `fact_telemetry_scored`) and KPI views uncovering a **35.59% baseline OEE** and **€1,257,372** in total reactive downtime losses, with **Line A (Bovisa)** driving **€694,555** (55%) of total losses.
* **Quantified Financial ROI (Excel):** Built a dynamic cost-benefit sensitivity model demonstrating **€449,510.67 in annual net savings** (a **35.8% total maintenance cost reduction**) by shifting caught failures from 4.5-hour emergency breakdowns to 1.5-hour scheduled interventions.
* **Executive Control Tower (Power BI):** Developed an interactive dashboard tracking real-time OEE, torque-vs.-RPM physical failure boundaries, shift cost breakdowns, and a ranked high-risk machine watchlist.

---

## 🏗️ System Architecture & Tech Stack
* **1. Python (`pandas`, `numpy`, `scikit-learn`, `matplotlib`):** Data cleaning, Star Schema generation, physics-based feature engineering, and Random Forest failure probability scoring.
* **2. SQL (`SQLite`):** Relational Star Schema (`dim_machines`, `dim_shifts`, `fact_telemetry_scored`) with Common Table Expressions (CTEs) and OEE financial KPI views.
* **3. Excel (`SUMIFS` Financial Modeling):** Dynamic cost-benefit comparison between Reactive Maintenance (€1.26M) and Predictive Maintenance (€807.9k), saving **€449,510.67/year**.
* **4. Power BI (`DAX` & Custom Control Tower UI):** Interactive 4-KPI executive dashboard with custom theme JSON and layout architecture.

---

## 📊 Dashboard & Financial Model Previews

### Power BI Executive Control Tower
![Power BI Dashboard](assets/powerbi_dashboard.png)

### Excel Maintenance Cost-Benefit ROI Model
![Excel ROI Model](assets/excel_roi_preview.png)

---

## 📂 Repository Structure
* `assets/` — Power BI Control Tower & Excel ROI model screenshots
* `data/raw/` — Raw UCI AI4I 2020 industrial milling telemetry (`ai4i2020.csv`)
* `data/processed/` — Cleaned Star Schema dimension & ML-scored fact tables
* `excel/` — `Maintenance_ROI_Model.xlsx` and SQL failure root-cause exports
* `powerbi/` — `Smart_Factory_Control_Tower.pbix`, `corporate_theme.json`, and `dashboard_bg.png`
* `sql/` — `02_kpi_views.sql` and `factory.db` SQLite relational warehouse
* `src/` — `run_pipeline.py`, `run_sql_queries.py`, and `create_bg.py`

---

## 🚀 How to Reproduce Locally
1. **Clone the repository:**
   `git clone https://github.com/Shruti-Bige/smart-factory-oee-predictive-maintenance.git`
2. **Install dependencies:**
   `pip install pandas numpy scikit-learn matplotlib`
3. **Run the Python ETL, Machine Learning & SQLite pipeline:**
   `python src/run_pipeline.py`
4. **Execute SQL KPI views and export financial summaries:**
   `python src/run_sql_queries.py`
5. **Explore Deliverables:** Open `excel/Maintenance_ROI_Model.xlsx` for the financial business case and `powerbi/Smart_Factory_Control_Tower.pbix` for the interactive dashboard.
