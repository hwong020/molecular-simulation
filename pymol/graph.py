import pandas as pd
import matplotlib.pyplot as plt
import os

# File paths
file1 = os.path.join("pymol", "angle_over_time.csv")         # Without ligand
file2 = os.path.join("pymol", "angle_over_time_2.csv")      # With ligand

# Read CSV files
df1 = pd.read_csv(file1)
df2 = pd.read_csv(file2)

# Rename columns if needed
for df in [df1, df2]:
    if "Angle(degrees)" in df.columns:
        df.rename(columns={"Angle(degrees)": "Angle"}, inplace=True)

# Plot
plt.figure(figsize=(12, 6))
plt.plot(df1["Frame"], df1["Angle"], label='No Ligand', color='blue')
plt.plot(df2["Frame"], df2["Angle"], label='With Ligand', color='red')

plt.xlabel("Frame Number")
plt.ylabel("Angle (degrees)")
plt.title("Backbone Angle (CA400–CA410–CA423) Over Time")
plt.grid(True)
plt.legend()
plt.tight_layout()

# Save first, then show
output_path = os.path.join("pymol", "anglegraph.png")
plt.savefig(output_path, dpi=300)
plt.show()
