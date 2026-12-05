import matplotlib.pyplot as plt
import numpy as np
import os

root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
xvg_dir = os.path.join(root_dir, "data", "xvg")
results_dir = os.path.join(root_dir, "results", "mindist")
os.makedirs(results_dir, exist_ok=True)

# Load .xvg files for the three residue pairs
data_33_69 = np.loadtxt(os.path.join(xvg_dir, 'mindist_33_69.xvg'), comments=['#', '@'])
data_32_39 = np.loadtxt(os.path.join(xvg_dir, 'mindist_32_39.xvg'), comments=['#', '@'])
data_29_88 = np.loadtxt(os.path.join(xvg_dir, 'mindist_29_88.xvg'), comments=['#', '@'])

# Extract time (ns) and distance (Å)
times_33_69 = data_33_69[:, 0] / 1000  # Convert ps to ns
distance_33_69 = data_33_69[:, 1] * 10  # Convert nm to Å
times_32_39 = data_32_39[:, 0] / 1000  # Convert ps to ns
distance_32_39 = data_32_39[:, 1] * 10  # Convert nm to Å
times_29_88 = data_29_88[:, 0] / 1000  # Convert ps to ns
distance_29_88 = data_29_88[:, 1] * 10  # Convert nm to Å

# Compute average distances (Å)
avg_distance_33_69 = np.mean(distance_33_69)
avg_distance_32_39 = np.mean(distance_32_39)
avg_distance_29_88 = np.mean(distance_29_88)

# Create figure with larger size
plt.figure(figsize=(12, 8))
plt.subplots_adjust(right=0.65)  # Reserve space for legend

# Plot data
plt.plot(times_33_69, distance_33_69, label="V33-Y69", color='#E63946', linewidth=2)  # Vivid red
plt.axhline(y=avg_distance_33_69, color='#E63946', linestyle='--', label=f"V33-Y69 = {avg_distance_33_69:.3f} Å")
plt.plot(times_32_39, distance_32_39, label="L32-W39", color="#0015FA", linewidth=2)  # Dark blue
plt.axhline(y=avg_distance_32_39, color="#0015FA", linestyle='--', label=f"L32-W39 = {avg_distance_32_39:.3f} Å")
plt.plot(times_29_88, distance_29_88, label="I29-Y88", color="#00FF1E", linewidth=2)  # Bright green
plt.axhline(y=avg_distance_29_88, color="#00FF1E", linestyle='--', label=f"I29-Y88 = {avg_distance_29_88:.3f} Å")

# Labels and title
plt.xlabel("Time (ns)", fontsize=20)
plt.ylabel("Minimum Distance (Å)", fontsize=20)
plt.title("Min Distance Between V33-Y69, L32-W39, and I29-Y88", pad=20, fontsize=20)

# Create legend handles
handles = [
    plt.plot([], [], color='#E63946', linestyle='-', linewidth=2, label="V33-Y69")[0],
    plt.plot([], [], color='#E63946', linestyle='--', label=f"V33-Y69 Avg = {avg_distance_33_69:.3f} Å")[0],
    plt.plot([], [], color="#0015FA", linestyle='-', linewidth=2, label="L32-W39")[0],
    plt.plot([], [], color="#0015FA", linestyle='--', label=f"L32-W39 Avg = {avg_distance_32_39:.3f} Å")[0],
    plt.plot([], [], color="#00FF1E", linestyle='-', linewidth=2, label="I29-Y88")[0],
    plt.plot([], [], color="#00FF1E", linestyle='--', label=f"I29-Y88 Avg = {avg_distance_29_88:.3f} Å")[0],
]

# Place legend outside to the right with smaller font
plt.legend(
    handles=handles,
    loc='center left',
    bbox_to_anchor=(1.02, 0.5),
    frameon=False,
    fontsize=18
)

plt.tick_params(axis='both', labelsize=20)

# Grid and layout
plt.grid(True, linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig(os.path.join(results_dir, "mindist_all_pairs.png"), dpi=400)
plt.show()
plt.close()