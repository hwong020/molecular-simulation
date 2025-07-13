import mdtraj as md
import os
import itertools
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import time
from matplotlib.patches import Rectangle

# ========== Start Timer ==========
start_time = time.time()

# ========== Parameters ==========
cutoff = 0.4    # nm for contact
threshold = 0.5 # occupancy threshold for filtering
progress_steps = 100  # % steps to show

# ========== Structural Annotations ==========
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

# ========== Paths ==========
script_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(script_dir, "..", "src")

# ========== Load Trajectories ==========
print("Loading trajectories...")
traj_bound = md.load(os.path.join(src_dir, "md_skip_gr_ligand.xtc"),
                     top=os.path.join(src_dir, "gr_ligand.pdb"))
traj_unbound = md.load(os.path.join(src_dir, "md_skip_gr_only.xtc"),
                       top=os.path.join(src_dir, "gr_only.pdb"))

# ========== Chain Selection ==========
protein_bound = traj_bound.atom_slice(
    traj_bound.topology.select("protein and chainid 1"))  # Chain B
protein_unbound = traj_unbound.atom_slice(
    traj_unbound.topology.select("protein and chainid 0"))  # Chain A

# ========== Structural Debug Check ==========
print("=== Structural Debug Check ===")
print(f"Selected from gr_ligand (chain B): {protein_bound.n_atoms} atoms, {len(list(protein_bound.topology.residues))} residues")
print(f"Selected from gr_only (chain A): {protein_unbound.n_atoms} atoms, {len(list(protein_unbound.topology.residues))} residues")
print()

# ========== Residue Matching ==========
def get_residue_dict(topology):
    res_dict = {}
    for res in topology.residues:
        chain_id = res.chain.index
        res_id = res.resSeq
        res_dict[(chain_id, res_id)] = res
    return res_dict

res_dict_bound = get_residue_dict(protein_bound.topology)
res_dict_unbound = get_residue_dict(protein_unbound.topology)
matched_keys = sorted(set(res_dict_bound.keys()) & set(res_dict_unbound.keys()))

residues_bound = [res_dict_bound[k] for k in matched_keys]
residues_unbound = [res_dict_unbound[k] for k in matched_keys]
residue_pairs = list(itertools.combinations(range(len(matched_keys)), 2))

print(f"Matched residues: {len(matched_keys)}")
print(f"Total residue pairs: {len(residue_pairs)}")

with open("matched_residues.txt", "w") as f:
    for idx, key in enumerate(matched_keys):
        f.write(f"{idx}: Chain {key[0]}, ResSeq {key[1]}\n")

# ========== Contact Occupancy Function ==========
def contact_occupancy_fast(traj, residues, pairs, cutoff_nm, label):
    print(f"\nComputing contact occupancy ({label}) [fast]...")
    n_frames = traj.n_frames
    occupancies = {}

    progress_intervals = max(1, len(pairs) // progress_steps)
    for idx, (i, j) in enumerate(pairs):
        if idx % progress_intervals == 0:
            print(f"Progress: {idx * 100 // len(pairs)}%")

        res1 = residues[i]
        res2 = residues[j]

        atoms1 = [a.index for a in res1.atoms if a.element.symbol != "H"]
        atoms2 = [a.index for a in res2.atoms if a.element.symbol != "H"]

        if not atoms1 or not atoms2:
            continue

        atom_pairs = np.array(list(itertools.product(atoms1, atoms2)))
        distances = md.compute_distances(traj, atom_pairs)
        contact_frames = np.any(distances < cutoff_nm, axis=1)
        occupancy = np.sum(contact_frames) / n_frames

        if occupancy > 0:
            occupancies[(i, j)] = occupancy

    print("Progress: 100% (done)")
    return occupancies

# ========== Compute Occupancies ==========
occ_bound = contact_occupancy_fast(protein_bound, residues_bound, residue_pairs, cutoff, "bound")
occ_unbound = contact_occupancy_fast(protein_unbound, residues_unbound, residue_pairs, cutoff, "unbound")

# ========== Filter by Occupancy Threshold ==========
filtered_pairs = [
    pair for pair in residue_pairs
    if occ_bound.get(pair, 0) > threshold or occ_unbound.get(pair, 0) > threshold
]
print(f"Filtered to {len(filtered_pairs)} pairs with occupancy > {threshold}")

# ========== Difference Matrix ==========
n_res = len(matched_keys)
diff_matrix = np.zeros((n_res, n_res))
for (i, j) in filtered_pairs:
    delta = occ_unbound.get((i, j), 0) - occ_bound.get((i, j), 0)
    if abs(delta) > 0.5:
        diff_matrix[i, j] = delta
        diff_matrix[j, i] = delta  # symmetric

# ========== Highlight Function ==========
def highlight_regions(ax, regions, color, label_prefix=None, alpha=0.2):
    for idx, (start, end) in enumerate(regions):
        indices = [i for i, (_, resseq) in enumerate(matched_keys) if start <= resseq <= end]
        if not indices:
            continue
        i_min, i_max = min(indices), max(indices)
        ax.add_patch(Rectangle((i_min, 0), i_max - i_min + 1, n_res,
                               linewidth=0, edgecolor=None, facecolor=color, alpha=alpha))
        ax.add_patch(Rectangle((0, i_min), n_res, i_max - i_min + 1,
                               linewidth=0, edgecolor=None, facecolor=color, alpha=alpha))
        if label_prefix:
            ax.text(i_min, -5, f"{label_prefix}{idx+1}", fontsize=6, rotation=90, color=color)

# ========== Plot Heatmap ==========
fig, ax = plt.subplots(figsize=(10, 8))
sns.heatmap(diff_matrix, cmap="bwr", center=0, square=True,
            cbar_kws={"label": "Unbound - Bound Occupancy"}, ax=ax)

plt.title("Residue Contact Occupancy Difference Heatmap (|Δ| > 0.5)")
plt.xlabel("Residue Index")
plt.ylabel("Residue Index")

# Annotate structural regions
highlight_regions(ax, helices, color='green', label_prefix="H")
highlight_regions(ax, loops, color='orange', label_prefix="L")
highlight_regions(ax, sheets, color='blue', label_prefix="S")

plt.tight_layout()
plt.savefig("contact_diff_heatmap_annotated.png", dpi=300)
plt.show()

# ========== End Timer ==========
end_time = time.time()
print(f"\nTotal execution time: {end_time - start_time:.2f} seconds")
