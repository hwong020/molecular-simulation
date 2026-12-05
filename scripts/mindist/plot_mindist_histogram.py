import numpy as np
import matplotlib
import os

# Suitable for WSL/headless environments
matplotlib.use("Agg")

import matplotlib.pyplot as plt

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
XVG_DIR = os.path.join(ROOT_DIR, "data", "xvg")
RESULTS_DIR = os.path.join(ROOT_DIR, "results", "mindist")

FILES = {
    "I29–Y88": (os.path.join(XVG_DIR, "mindist_29_88.xvg"), "royalblue"),
    "L32–W39": (os.path.join(XVG_DIR, "mindist_32_39.xvg"), "darkorange"),
    "V33–Y69": (os.path.join(XVG_DIR, "mindist_33_69.xvg"), "seagreen"),
}

BIN_WIDTH = 0.1       # Å
MIN_DISTANCE = 1.5    # Å
MAX_DISTANCE = 4.5    # Å
HIST_ALPHA = 0.35     # Lower transparency: increase this value
OUTPUT_FILE = os.path.join(RESULTS_DIR, "mindist_percentage_histogram.png")
AXIS_LABEL_FONT_SIZE = 16
TICK_FONT_SIZE = 16
TITLE_FONT_SIZE = 20
LEGEND_FONT_SIZE = 14


def read_xvg(filename):
    """Read minimum distances from a GROMACS XVG file."""
    data = np.loadtxt(filename, comments=("@", "#"))

    if data.ndim == 1:
        data = data.reshape(1, -1)

    # Second column is distance in nm; convert to Å
    return data[:, 1] * 10.0


bins = np.arange(
    MIN_DISTANCE,
    MAX_DISTANCE + BIN_WIDTH / 2,
    BIN_WIDTH,
)

fig, ax = plt.subplots(figsize=(9, 6))

for label, (filename, colour) in FILES.items():
    distances = read_xvg(filename)
    weights = np.full(distances.size, 100.0 / distances.size)

    outside = np.count_nonzero(
        (distances < MIN_DISTANCE) | (distances > MAX_DISTANCE)
    )

    print(f"{label}:")
    print(f"  Frames: {distances.size}")
    print(f"  Range: {distances.min():.3f}–{distances.max():.3f} Å")
    print(f"  Mean: {distances.mean():.3f} Å")
    print(f"  Frames outside plotted range: {outside}")

    # Histogram
    ax.hist(
        distances,
        bins=bins,
        weights=weights,
        color=colour,
        edgecolor=colour,
        linewidth=1.0,
        alpha=HIST_ALPHA,
        label=f"{label} histogram",
    )

    # Dotted mean line using the same colour
    ax.axvline(
        distances.mean(),
        color=colour,
        linestyle=":",
        linewidth=2.5,
        label=f"{label} mean = {distances.mean():.2f} Å",
    )

ax.set_xlabel("Minimum distance (Å)", fontsize=AXIS_LABEL_FONT_SIZE)
ax.set_ylabel("% of frames", fontsize=AXIS_LABEL_FONT_SIZE)
ax.set_title(
    "Minimum Distance Distributions of Key Inter-residue Contacts",
    fontsize=TITLE_FONT_SIZE,
)
ax.set_xlim(MIN_DISTANCE, MAX_DISTANCE)
ax.set_xticks(np.arange(1.5, 4.51, 0.5))
ax.tick_params(axis="both", labelsize=TICK_FONT_SIZE)
ax.legend(frameon=False, fontsize=LEGEND_FONT_SIZE)
ax.grid(axis="y", alpha=0.2)

fig.tight_layout()
os.makedirs(RESULTS_DIR, exist_ok=True)
fig.savefig(OUTPUT_FILE, dpi=300, bbox_inches="tight")

print(f"\nSaved: {OUTPUT_FILE}")