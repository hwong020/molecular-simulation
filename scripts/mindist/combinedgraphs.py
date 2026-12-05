import numpy as np
import matplotlib.pyplot as plt
import os
from matplotlib.patches import Patch
from matplotlib import transforms

# --- Get directory where the script is located ---
script_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.abspath(os.path.join(script_dir, "..", ".."))
xvg_dir = os.path.join(root_dir, "data", "xvg")
results_dir = os.path.join(root_dir, "results", "structure_angles")
os.makedirs(results_dir, exist_ok=True)

# --- Define RMSF file paths ---
files_1 = [os.path.join(xvg_dir, f"rmsf_gr_{i}.xvg") for i in range(1, 4)]
files_2 = [os.path.join(xvg_dir, f"rmsf_gr_only_{i}.xvg") for i in range(1, 4)]

# --- Load first dataset ---
all_rmsf_1 = []
x = None
for fname in files_1:
    x_local = []
    y_local = []
    with open(fname) as fh:
        for line in fh:
            if line.startswith(("#", "@")):
                continue
            parts = line.strip().split()
            if len(parts) >= 2:
                x_local.append(float(parts[0]))
                y_local.append(float(parts[1]) * 10.0)  # nm -> Å
    if x is None:
        x = np.array(x_local)
    all_rmsf_1.append(y_local)

rmsf_mean_1 = np.mean(all_rmsf_1, axis=0)
rmsf_std_1 = np.std(all_rmsf_1, axis=0)

# --- Load second dataset ---
all_rmsf_2 = []
for fname in files_2:
    y2_local = []
    with open(fname) as fh:
        for line in fh:
            if line.startswith(("#", "@")):
                continue
            parts = line.strip().split()
            if len(parts) >= 2:
                y2_local.append(float(parts[1]) * 10.0)  # nm -> Å
    all_rmsf_2.append(y2_local)

rmsf_mean_2 = np.mean(all_rmsf_2, axis=0)
rmsf_std_2 = np.std(all_rmsf_2, axis=0)

# --- Secondary structure regions ---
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

# Loops to suppress labeling (1-based indices)
suppress_loops = {2, 3, 5, 6, 9, 10}

# --- Plot setup ---
fig, ax = plt.subplots(figsize=(14, 7))
plt.subplots_adjust(right=0.65, top=0.80)

# --- RMSF plots ---
ax.plot(x, rmsf_mean_1, color="blue", label="With GLP1")
ax.fill_between(x, rmsf_mean_1 - rmsf_std_1, rmsf_mean_1 + rmsf_std_1,
                color="blue", alpha=0.2)
ax.plot(x, rmsf_mean_2, color="red", label="Without GLP1")
ax.fill_between(x, rmsf_mean_2 - rmsf_std_2, rmsf_mean_2 + rmsf_std_2,
                color="red", alpha=0.2)

# --- Y limit and transforms ---
y_max = max((rmsf_mean_1 + rmsf_std_1).max(),
            (rmsf_mean_2 + rmsf_std_2).max())
ax.set_ylim(top=y_max * 1.25)

data_axes_transform = transforms.blended_transform_factory(ax.transData, ax.transAxes)
y_above_axes = 1.04
y_inside_axes = 0.9

id_fontsize = 12
num_fontsize = 11

# --- Annotation helper ---
def annotate_regions(regions, prefix, color, suppress_ids=None, show_id=True, show_nums=True, rot_nums=False):
    idx = 0
    for (start, end) in regions:
        length = end - start + 1
        if length <= 3:
            ax.axvspan(start, end, color=color, alpha=0.3)
            continue

        idx += 1
        mid = (start + end) / 2.0
        ax.axvspan(start, end, color=color, alpha=0.3)

        suppressed = suppress_ids and idx in suppress_ids

        if show_id and not suppressed:
            ax.text(mid, y_above_axes, f"{prefix}{idx}",
                    ha="center", va="bottom",
                    fontsize=id_fontsize, fontweight='bold',
                    transform=data_axes_transform,
                    clip_on=False)

        if show_nums and not suppressed:
            ax.text(mid, y_inside_axes, f"{start}–{end}",
                    ha="center", va="top",
                    rotation=90 if rot_nums else 0,
                    rotation_mode='anchor',
                    fontsize=num_fontsize, color="black",
                    transform=data_axes_transform,
                    clip_on=False)

# --- Annotate all regions ---
annotate_regions(helices, prefix="H", color="peachpuff", show_id=True, show_nums=True, rot_nums=True)
annotate_regions(loops, prefix="L", color="palegreen", suppress_ids=suppress_loops,
                 show_id=True, show_nums=True, rot_nums=True)
annotate_regions(sheets, prefix="S", color="lightskyblue", show_id=False, show_nums=False)

# --- Legend ---
structure_patches = [
    Patch(facecolor="peachpuff", alpha=0.3, label="Helices"),
    Patch(facecolor="palegreen", alpha=0.3, label="Loops"),
    Patch(facecolor="lightskyblue", alpha=0.3, label="Sheets")
]

handles = [
    ax.plot([], [], color="blue", label="With GLP1")[0],
    ax.plot([], [], color="red", label="Without GLP1")[0],
    *structure_patches
]

ax.set_title("Mean RMSF of GLP1R with and without GLP1", pad=55, fontsize=20)
ax.set_xlabel("Residue Index", fontsize=20)
ax.set_ylabel("RMSF (Å)", fontsize=20)
ax.legend(
    handles=handles,
    loc='center left',
    bbox_to_anchor=(1.02, 0.5),
    frameon=False,
    fontsize=16
)

ax.tick_params(axis='both', which='major', labelsize=16)
ax.grid(True)
plt.tight_layout()

# --- Save output ---
output_path = os.path.join(results_dir, "rmsfgraph.png")
plt.savefig(output_path, dpi=300, bbox_inches='tight')
plt.show()
plt.close()
