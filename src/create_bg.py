import matplotlib.pyplot as plt
import matplotlib.patches as patches

fig, ax = plt.subplots(figsize=(12.8, 7.2), dpi=100)
ax.set_xlim(0, 1280)
ax.set_ylim(720, 0)
ax.axis("off")
plt.subplots_adjust(left=0, right=1, top=1, bottom=0)

# Ice-Blue Canvas
ax.add_patch(patches.Rectangle((0, 0), 1280, 720, facecolor="#EAF3FC"))

# Top Dark Navy Header
ax.add_patch(patches.Rectangle((0, 0), 1280, 68, facecolor="#062B4F"))
ax.add_patch(patches.FancyBboxPatch((24, 18), 32, 32, boxstyle="round,pad=0,rounding_size=6", facecolor="#1479C9", edgecolor="none"))
ax.text(72, 34, "Smart Factory OEE & Predictive Maintenance Control Tower", fontsize=15, fontweight="bold", color="#FFFFFF", va="center")
ax.text(72, 53, "Visualizing Performance. Preventing Downtime. | Bovisa & Lecco CNC Operations", fontsize=9.5, color="#A3C6E8", va="center")

# Right Date Pill
ax.add_patch(patches.FancyBboxPatch((1080, 20), 175, 28, boxstyle="round,pad=0,rounding_size=6", facecolor="#0C3B6A", edgecolor="#1E568E"))
ax.text(1167, 34, "Nov 2026 – Dec 2026", fontsize=9.5, color="#FFFFFF", ha="center", va="center")

# Left Navy Navigation Sidebar
ax.add_patch(patches.Rectangle((0, 68), 68, 624, facecolor="#062B4F"))
ax.add_patch(patches.FancyBboxPatch((8, 84), 52, 42, boxstyle="round,pad=0,rounding_size=6", facecolor="#1479C9", edgecolor="none"))
for idx, label in enumerate(["Overview", "Telemetry", "ML Risk", "ROI Model"]):
    ax.text(34, 105 + idx * 42, label, fontsize=8.5, fontweight="bold" if idx == 0 else "normal", color="#FFFFFF" if idx == 0 else "#8FB5DA", ha="center", va="center")

# Row 1: 4 White KPI Card Boxes
card_specs = [(84, "#062B4F", "OEE", "#00A6A6"), (382, "#FFB000", "€", "#FFFFFF"), (680, "#EF4444", "!", "#FFFFFF"), (978, "#00A6A6", "ML", "#FFFFFF")]
for x, bg_c, sym, txt_c in card_specs:
    ax.add_patch(patches.FancyBboxPatch((x, 84), 282, 92, boxstyle="round,pad=0,rounding_size=8", facecolor="#FFFFFF", edgecolor="#D0E2F5"))
    ax.add_patch(patches.Circle((x + 38, 130), 20, facecolor=bg_c))
    ax.text(x + 38, 130, sym, fontsize=11, fontweight="bold", color=txt_c, ha="center", va="center")

# Chart Containers + Dark Navy Headers
containers = [
    (84, 192, 520, 484, "Physical Failure Boundary (Torque vs. Rotational Speed)"),
    (620, 192, 440, 232, "Downtime Loss (€) by Production Line & Shift"),
    (620, 440, 440, 236, "Priority Maintenance Watchlist (High-Risk Machines)"),
    (1076, 192, 184, 484, "Key Insights & Filter"),
]
for x, y, w, h, title in containers:
    ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=8", facecolor="#FFFFFF", edgecolor="#D0E2F5"))
    ax.add_patch(patches.Rectangle((x, y), w, 40, facecolor="#062B4F"))
    ax.text(x + 14, y + 20, title, fontsize=10, fontweight="bold", color="#FFFFFF", va="center")

# Key Insights Text
insights = [
    ("• Line A Bottleneck:", "#142D4E", "bold", 258),
    ("€694.5k reactive loss", "#475569", "normal", 274),
    ("• ML Recall: 65.0%", "#142D4E", "bold", 304),
    ("0.965 ROC-AUC score", "#475569", "normal", 320),
    ("• Est. Annual Savings:", "#142D4E", "bold", 350),
    ("€449,510.67 / yr", "#00A6A6", "bold", 366),
]
for txt, col, wt, y_pos in insights:
    ax.text(1090, y_pos, txt, fontsize=9, fontweight=wt, color=col, va="center")

# Bottom Navy Footer
ax.add_patch(patches.Rectangle((0, 692), 1280, 28, facecolor="#062B4F"))
ax.text(24, 706, "Drive More Efficiency with Data | UCI AI4I 2020 Dataset • Python Random Forest • SQLite • Power BI", fontsize=8.5, color="#A3C6E8", va="center")

out_path = r"B:\smart-factory-oee-predictive-maintenance\powerbi\dashboard_bg.png"
plt.savefig(out_path, dpi=100)
plt.close()
print("Saved powerbi/dashboard_bg.png successfully!")
