import numpy as np
import matplotlib.pyplot as plt
import os

# --- Get directory where the script is located ---
script_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(script_dir, "..", "src")

# --- Define RMSF file paths ---
files_1 = [os.path.join(src_dir, f"rmsf_gr_{i}.xvg") for i in range(1, 4)]
files_2 = [os.path.join(src_dir, f"rmsf_gr_only_{i}.xvg") for i in range(1, 4)]

# --- Load first dataset ---
all_rmsf_1 = []
for fname in files_1:
    x = []
    y = []
    with open(fname) as file:
        for line in file:
            if line.startswith(("#", "@")):
                continue
            parts = line.strip().split()
            if len(parts) >= 2:
                x.append(float(parts[0]))
                y.append(float(parts[1]))
    all_rmsf_1.append(y)
rmsf_mean_1 = np.mean(all_rmsf_1, axis=0)
rmsf_std_1 = np.std(all_rmsf_1, axis=0)

# --- Load second dataset ---
all_rmsf_2 = []
for fname in files_2:
    y2 = []
    with open(fname) as file:
        for line in file:
            if line.startswith(("#", "@")):
                continue
            parts = line.strip().split()
            if len(parts) >= 2:
                y2.append(float(parts[1]))
    all_rmsf_2.append(y2)
rmsf_mean_2 = np.mean(all_rmsf_2, axis=0)
rmsf_std_2 = np.std(all_rmsf_2, axis=0)

# Regions
helices = [
    (32, 51), (92, 94), (140, 168), (170, 172), (175, 205),
    (207, 215), (220, 222), (224, 256), (262, 291), (304, 334),
    (345, 360), (362, 368), (372, 374), (378, 402), (407, 422)
]

loops = [
    (29, 31), (52, 77), (85, 91), (95, 98), (105, 129),
    (136, 139), (169, 169), (173, 174), (206, 206), (216, 219),
    (223, 223), (257, 261), (292, 303), (335, 338), (344, 344),
    (361, 361), (369, 371), (375, 377), (403, 406)
]

sheets = [
    (78, 84), (99, 104)
]

# Plot setup
plt.figure(figsize=(14, 7))

# Plot RMSF traces
plt.plot(x, rmsf_mean_1, color="blue", label="With Ligand")
plt.fill_between(x, rmsf_mean_1 - rmsf_std_1, rmsf_mean_1 + rmsf_std_1,
                 color="blue", alpha=0.2)
plt.plot(x, rmsf_mean_2, color="red", label="Without Ligand")
plt.fill_between(x, rmsf_mean_2 - rmsf_std_2, rmsf_mean_2 + rmsf_std_2,
                 color="red", alpha=0.2)

# Get max y for label placement
y_max = max((rmsf_mean_1 + rmsf_std_1).max(),
            (rmsf_mean_2 + rmsf_std_2).max())

# Positions for text labels
y_top_helices = y_max * 1.08
y_ranges_helices = y_max * 0.98

y_top_loops = y_max * 1.14
y_ranges_loops = y_max * 0.98

y_top_sheets = y_max * 1.08
y_ranges_sheets = y_max * 0.98

# Highlight and label helices
for i, (start, end) in enumerate(helices, start=1):
    mid = (start + end) / 2
    plt.axvspan(start, end, color="peachpuff", alpha=0.3)
    plt.text(mid, y_top_helices, f"H{i}", ha="center", va="bottom",
             fontsize=6, color="black")
    plt.text(mid, y_ranges_helices, f"{start}–{end}", ha="center", va="bottom",
             fontsize=5, color="black", rotation = 90)

# Highlight and label loops
for i, (start, end) in enumerate(loops, start=1):
    mid = (start + end) / 2
    plt.axvspan(start, end, color="palegreen", alpha=0.3)
    plt.text(mid, y_top_loops, f"L{i}", ha="center", va="bottom",
             fontsize=6, color="black")
    plt.text(mid, y_ranges_loops, f"{start}–{end}", ha="center", va="bottom",
             fontsize=5, color="black", rotation = 90)

# Highlight and label sheets
for i, (start, end) in enumerate(sheets, start=1):
    mid = (start + end) / 2
    plt.axvspan(start, end, color="lightskyblue", alpha=0.3)
    plt.text(mid, y_top_sheets, f"S{i}", ha="center", va="bottom",
             fontsize=6, color="black")
    plt.text(mid, y_ranges_sheets, f"{start}–{end}", ha="center", va="bottom",
             fontsize=5, color="black", rotation = 90)

# Legend placement
plt.legend(
    loc='lower right',
    bbox_to_anchor=(1.0, 1.15),  # (x=right, y=above axes)
    frameon=False
)
plt.subplots_adjust(top=0.75)  # Give enough vertical space


# Dummy patches for legend
plt.scatter([], [], color="peachpuff", alpha=0.3, label="Helices")
plt.scatter([], [], color="palegreen", alpha=0.3, label="Loops")
plt.scatter([], [], color="lightskyblue", alpha=0.3, label="Sheets")

# Labels, title, legend
plt.title("Mean RMSF of GLP1R with and without the ligand", pad=90)
plt.xlabel("Residue Index")
plt.ylabel("RMSF (nm)")
plt.legend()
plt.grid(True)
plt.tight_layout()

# Save first, then show
output_path = os.path.join("graphing", "rmsfgraph.png")
plt.savefig(output_path, dpi=300)
plt.show()