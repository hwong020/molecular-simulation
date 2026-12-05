import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os
import matplotlib.gridspec as gridspec

root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
tables_dir = os.path.join(root_dir, "data", "tables")
results_dir = os.path.join(root_dir, "results", "contacts_heatmap")
os.makedirs(results_dir, exist_ok=True)

# Load CSV
df = pd.read_csv(os.path.join(tables_dir, "contact_diff_matrix.csv"), index_col=0)

# Extract numeric residue numbers
def extract_resnums(labels):
    return [int(str(label).split(":")[1]) for label in labels]

df.index = extract_resnums(df.index)
df.columns = extract_resnums(df.columns)

# Reindex to full range
full_range = list(range(29, 424))
df = df.reindex(index=full_range, columns=full_range, fill_value=0)
df = df.iloc[::-1]  # Flip y-axis

# Create figure with custom GridSpec layout
fig = plt.figure(figsize=(10, 10))
gs = gridspec.GridSpec(ncols=2, nrows=1, width_ratios=[20, 1], wspace=0.3)

# Heatmap
ax = fig.add_subplot(gs[0])
cbar_ax = fig.add_subplot(gs[1])

sns.heatmap(
    df,
    cmap="bwr",
    center=0,
    square=True,
    cbar_ax=cbar_ax,
    cbar_kws={"label": "Unbound - Bound Occupancy"},
    ax=ax,
)

# Titles and labels
ax.set_title("Residue Contact Occupancy Difference Heatmap", fontsize=24, pad=20)
ax.set_xlabel("Residue", fontsize=24)
ax.set_ylabel("Residue", fontsize=24)

# Tick settings
tick_interval = 50
tick_locs = np.arange(29, 424, tick_interval)

ax.set_xticks(tick_locs)
ax.set_xticklabels(tick_locs, fontsize=20, rotation=90)

ax.set_yticks(tick_locs)
ax.set_yticklabels(tick_locs[::-1], fontsize=20)  # flipped y

# Ensure axes are visible by setting spine properties
ax.spines['top'].set_visible(True)
ax.spines['bottom'].set_visible(True)
ax.spines['left'].set_visible(True)
ax.spines['right'].set_visible(True)
ax.spines['top'].set_linewidth(1.5)
ax.spines['bottom'].set_linewidth(1.5)
ax.spines['left'].set_linewidth(1.5)
ax.spines['right'].set_linewidth(1.5)
ax.spines['top'].set_color('black')
ax.spines['bottom'].set_color('black')
ax.spines['left'].set_color('black')
ax.spines['right'].set_color('black')

# Aspect
ax.set_aspect('equal', adjustable='box')

# Colorbar formatting
cbar_ax.tick_params(labelsize=12)
cbar_ax.set_ylabel(r"$\Delta O = O_{UB} - O_{B}$", fontsize=20)

# Define output path
output_path = os.path.join(results_dir, "contact_diff_heatmap.png")

plt.tight_layout()
plt.savefig(output_path, dpi=400)
plt.show()