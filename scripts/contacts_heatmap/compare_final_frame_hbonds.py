import mdtraj as md
import os
import time

# Paths
root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
src_dir = os.path.join(root_dir, "src")
structures_dir = os.path.join(root_dir, "data", "structures")
tables_dir = os.path.join(root_dir, "data", "tables")
os.makedirs(tables_dir, exist_ok=True)
top_ligand = os.path.join(structures_dir, "gr_ligand.pdb")
traj_ligand = os.path.join(src_dir, "md_skip_gr_ligand.xtc")

top_only = os.path.join(structures_dir, "gr_only.pdb")
traj_only = os.path.join(src_dir, "md_skip_gr_only.xtc")

# Load first and last frames only
print("Loading first and last frames...")
t0 = time.time()
traj1 = md.load(traj_ligand, top=top_ligand, frame=[0, -1])
traj2 = md.load(traj_only, top=top_only, frame=[0, -1])
print(f"Loaded in {time.time() - t0:.2f} seconds")

# Hydrogen bonds (initial and final)
hbonds1_initial = md.baker_hubbard(traj1[0], freq=0.0, periodic=False)
hbonds1_final   = md.baker_hubbard(traj1[1], freq=0.0, periodic=False)
hbonds2_initial = md.baker_hubbard(traj2[0], freq=0.0, periodic=False)
hbonds2_final   = md.baker_hubbard(traj2[1], freq=0.0, periodic=False)

# Function to convert hbonds to residue-residue pairs
def hbond_res_pairs(hbonds, topology):
    pairs = set()
    for donor_idx, hydrogen_idx, acceptor_idx in hbonds:
        donor_res = topology.atom(donor_idx).residue
        acceptor_res = topology.atom(acceptor_idx).residue
        pair = f"{donor_res.name}{donor_res.resSeq}-{acceptor_res.name}{acceptor_res.resSeq}"
        pairs.add(pair)
    return pairs

# Convert to residue-residue pairs
pairs1 = hbond_res_pairs(hbonds1_final, traj1.topology)
pairs2 = hbond_res_pairs(hbonds2_final, traj2.topology)

# Compare
formed = pairs1 - pairs2  # present only in ligand-bound
broken = pairs2 - pairs1  # lost due to ligand

# Save output
output_file = os.path.join(tables_dir, "initial_vs_final_bond_changes.txt")
with open(output_file, "w") as f:
    f.write("Hydrogen Bonds Formed (ligand-bound only):\n")
    for bond in sorted(formed):
        f.write(f"{bond}\n")
    f.write("\nHydrogen Bonds Broken (ligand-free only):\n")
    for bond in sorted(broken):
        f.write(f"{bond}\n")

print(f"Done! Results saved to {output_file}")
