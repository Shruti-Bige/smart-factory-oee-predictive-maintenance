import os
import sqlite3
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, roc_auc_score

# Set base paths relative to B:\smart-factory-oee-predictive-maintenance
BASE_DIR = r"B:\smart-factory-oee-predictive-maintenance"
RAW_PATH = os.path.join(BASE_DIR, "data", "raw", "ai4i2020.csv")
PROCESSED_DIR = os.path.join(BASE_DIR, "data", "processed")
DB_PATH = os.path.join(BASE_DIR, "sql", "factory.db")

os.makedirs(PROCESSED_DIR, exist_ok=True)

def main():
    print("1. Loading raw UCI AI4I 2020 dataset...")
    np.random.seed(42)
    df = pd.read_csv(RAW_PATH)

    # --- STEP A: CREATE DIMENSION TABLES ---
    dim_shifts = pd.DataFrame({
        "shift_id": list((1, 2, 3)),
        "shift_name": ["Morning (06:00-14:00)", "Afternoon (14:00-22:00)", "Night (22:00-06:00)"],
        "supervisor": ["Marco Rossi", "Elena Bianchi", "Luca Colombo"],
        "planned_production_mins": list((450, 450, 420)),
        "labor_cost_multiplier": list((1.0, 1.15, 1.35))
    })

    machines_data = [
        ("MCH-A01", "Line_A_Bovisa", "L", "DMG Mori CMX 600", 2019, 320.0, 1450.0),
        ("MCH-A02", "Line_A_Bovisa", "L", "DMG Mori CMX 600", 2019, 320.0, 1450.0),
        ("MCH-A03", "Line_A_Bovisa", "L", "Haas VF-2",        2018, 290.0, 1200.0),
        ("MCH-A04", "Line_A_Bovisa", "L", "Haas VF-2",        2020, 310.0, 1250.0),
        ("MCH-B01", "Line_B_Bovisa", "M", "Mazak VCN-530C",   2020, 480.0, 2100.0),
        ("MCH-B02", "Line_B_Bovisa", "M", "Mazak VCN-530C",   2021, 500.0, 2100.0),
        ("MCH-B03", "Line_B_Bovisa", "M", "Okuma GENOS M560", 2019, 460.0, 1950.0),
        ("MCH-B04", "Line_B_Bovisa", "M", "Okuma GENOS M560", 2022, 520.0, 2200.0),
        ("MCH-C01", "Line_C_Lecco",  "H", "Hermle C 42 U",    2021, 850.0, 3800.0),
        ("MCH-C02", "Line_C_Lecco",  "H", "Hermle C 42 U",    2022, 880.0, 3950.0),
        ("MCH-C03", "Line_C_Lecco",  "H", "Makino D500",      2020, 810.0, 3600.0),
        ("MCH-C04", "Line_C_Lecco",  "H", "Makino D500",      2023, 920.0, 4100.0),
    ]
    dim_machines = pd.DataFrame(machines_data, columns=[
        "machine_id", "production_line", "quality_tier", "machine_model",
        "install_year", "hourly_output_val_eur", "avg_repair_cost_eur"
    ])

    # --- STEP B: CLEAN & ENRICH TELEMETRY ---
    start_time = datetime(2025, 1, 1, 6, 0, 0)
    df["timestamp"] = [start_time + timedelta(minutes=15 * i) for i in range(len(df))]
    df["shift_id"] = df["timestamp"].dt.hour.apply(lambda h: 1 if 6 <= h < 14 else (2 if 14 <= h < 22 else 3))

    tier_to_machines = dim_machines.groupby("quality_tier")["machine_id"].apply(list).to_dict()
    df["machine_id"] = df["Type"].apply(lambda t: np.random.choice(tier_to_machines[t]))

    df = df.rename(columns={
        "UDI": "telemetry_id",
        "Product ID": "product_id",
        "Type": "quality_tier",
        "Air temperature [K]": "air_temp_k",
        "Process temperature [K]": "process_temp_k",
        "Rotational speed [rpm]": "rotational_speed_rpm",
        "Torque [Nm]": "torque_nm",
        "Tool wear [min]": "tool_wear_min",
        "Machine failure": "machine_failure",
        "TWF": "tool_wear_failure",
        "HDF": "heat_dissipation_failure",
        "PWF": "power_failure",
        "OSF": "overstrain_failure",
        "RNF": "random_failure"
    })

    # Physics-based Feature Engineering
    df["temp_diff_k"] = (df["process_temp_k"] - df["air_temp_k"]).round(2)
    df["mechanical_power_w"] = (df["torque_nm"] * (df["rotational_speed_rpm"] * 2 * np.pi / 60)).round(2)

    # --- STEP C: PREDICTIVE MAINTENANCE ML MODEL ---
    print("2. Training Random Forest Predictive Maintenance model...")
    features = ["air_temp_k", "process_temp_k", "rotational_speed_rpm", "torque_nm", "tool_wear_min", "temp_diff_k", "mechanical_power_w"]
    X = df[features]
    y = df["machine_failure"]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
    clf = RandomForestClassifier(n_estimators=150, class_weight="balanced", random_state=42)
    clf.fit(X_train, y_train)

    y_pred = clf.predict(X_test)
    y_prob = clf.predict_proba(X_test)[:, 1]
    print(f"   Model ROC-AUC Score: {roc_auc_score(y_test, y_prob):.3f}")
    print(classification_report(y_test, y_pred))

    # Score entire dataset for Power BI Watchlist
    df["failure_probability"] = clf.predict_proba(X)[:, 1].round(4)
    df["risk_tier"] = pd.cut(
        df["failure_probability"],
        bins=list((-0.01, 0.30, 0.70, 1.01)),
        labels=["Low", "Medium", "High"]
    )

    # Save processed CSVs
    dim_shifts.to_csv(os.path.join(PROCESSED_DIR, "dim_shifts.csv"), index=False)
    dim_machines.to_csv(os.path.join(PROCESSED_DIR, "dim_machines.csv"), index=False)
    df.to_csv(os.path.join(PROCESSED_DIR, "fact_telemetry_scored.csv"), index=False)

    # --- STEP D: LOAD INTO SQLITE DATA WAREHOUSE ---
    print("3. Building SQLite Data Warehouse (sql/factory.db)...")
    conn = sqlite3.connect(DB_PATH)
    dim_shifts.to_sql("dim_shifts", conn, if_exists="replace", index=False)
    dim_machines.to_sql("dim_machines", conn, if_exists="replace", index=False)
    df.to_sql("fact_telemetry_scored", conn, if_exists="replace", index=False)
    conn.close()

    print("\nDONE! All processed CSVs and factory.db created successfully.")

if __name__ == "__main__":
    main()
