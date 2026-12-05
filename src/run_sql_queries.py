import os
import sqlite3
import pandas as pd

BASE_DIR = r"B:\smart-factory-oee-predictive-maintenance"
DB_PATH = os.path.join(BASE_DIR, "sql", "factory.db")
SQL_PATH = os.path.join(BASE_DIR, "sql", "02_kpi_views.sql")
EXCEL_DIR = os.path.join(BASE_DIR, "excel")

os.makedirs(EXCEL_DIR, exist_ok=True)

conn = sqlite3.connect(DB_PATH)
with open(SQL_PATH, "r") as f:
    conn.executescript(f.read())

df_oee = pd.read_sql_query("SELECT * FROM vw_oee_financial_summary ORDER BY total_downtime_loss_eur DESC;", conn)
df_causes = pd.read_sql_query("SELECT * FROM vw_failure_root_causes;", conn)

df_oee.to_csv(os.path.join(EXCEL_DIR, "sql_oee_financial_summary.csv"), index=False)
df_causes.to_csv(os.path.join(EXCEL_DIR, "sql_failure_root_causes.csv"), index=False)
conn.close()

print("SQL Views created! Top 5 Costliest Machine-Shift Combinations:")
print(df_oee[["machine_id", "production_line", "shift_name", "total_failures", "total_downtime_loss_eur", "oee_pct"]].head())
