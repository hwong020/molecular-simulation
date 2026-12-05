import pandas as pd
import matplotlib.pyplot as plt
import os

# File paths
root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
tables_dir = os.path.join(root_dir, "data", "tables")
results_dir = os.path.join(root_dir, "results", "structure_angles")
os.makedirs(results_dir, exist_ok=True)
file1 = os.path.join(tables_dir, "angle_over_time.csv")         # Without ligand
file2 = os.path.join(tables_dir, "angle_over_time_2.csv")      # With ligand

# Read CSV files
df1 = pd.read_csv(file1)
df2 = pd.read_csv(file2)

# Rename columns if needed
for df in [df1, df2]:
    if "Angle(degrees)" in df.columns:
        df.rename(columns={"Angle(degrees)": "Angle"}, inplace=True)

# Plot
plt.figure(figsize=(12, 6))
plt.plot(df1["Frame"], df1["Angle"], label='No GLP1', color='red')
plt.plot(df2["Frame"], df2["Angle"], label='With GLP1', color='blue')

plt.xlabel("Frame Number", fontsize=20)
plt.ylabel("Angle (degrees)", fontsize=20)
plt.title("Backbone Angle (W39–Y69-Y88) Over Time", fontsize=24)
plt.grid(True)
plt.legend(fontsize=18)

# Increase tick label font size
plt.tick_params(axis='both', labelsize=20)  # Adjust font size for x and y axes

plt.tight_layout()

# Save first, then show
output_path = os.path.join(results_dir, "anglegraph.png")
plt.savefig(output_path, dpi=300)
plt.show()