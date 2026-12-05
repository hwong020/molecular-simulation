import mdtraj as md
import time
import os
import numpy as np

start_time = time.time()

# === File paths ===
root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
src_dir = os.path.join(root_dir, "src")
structures_dir = os.path.join(root_dir, "data", "structures")
tables_dir = os.path.join(root_dir, "data", "tables")
os.makedirs(tables_dir, exist_ok=True)
ligand_pdb = os.path.join(structures_dir, "gr_ligand.pdb")
ligand_xtc = os.path.join(src_dir, "md_skip_gr_ligand.xtc")
only_pdb = os.path.join(structures_dir, "gr_only.pdb")
only_xtc = os.path.join(src_dir, "md_skip_gr_only.xtc")

# === Load first frame only ===
traj_ligand = md.load(ligand_xtc, top=ligand_pdb)[0]
traj_only = md.load(only_xtc, top=only_pdb)[0]

# === Salt bridges ===
def get_salt_bridges(traj, cutoff=0.4):  # nm
    acidic = traj.topology.select("resname ASP GLU and name OE1 OE2 OD1 OD2")
    basic = traj.topology.select("resname ARG LYS and name NH1 NH2 NZ")
    pairs = [
        [a, b]
        for a in acidic
        for b in basic
        if traj.topology.atom(a).residue.index != traj.topology.atom(b).residue.index
    ]
    if not pairs:
        return set()

    distances = md.compute_distances(traj, pairs)[0]
    bridge_set = {
        tuple(sorted((
            traj.topology.atom(a).residue.index,
            traj.topology.atom(b).residue.index
        )))
        for (a, b), d in zip(pairs, distances)
        if d < cutoff
    }
    return bridge_set

# === Hydrogen bonds ===
def get_hydrogen_bonds(traj):
    hbond_triplets = md.baker_hubbard(traj, freq=0.0, periodic=False)  # freq doesn't matter with 1 frame
    hb_set = {
        tuple(sorted((
            traj.topology.atom(d).residue.index,
            traj.topology.atom(a).residue.index
        )))
        for d, h, a in hbond_triplets
        if traj.topology.atom(d).residue.index != traj.topology.atom(a).residue.index
    }
    print("Hydrogen bonds detected.")
    return hb_set

# === Hydrophobic contacts ===
def get_hydrophobic_contacts(traj, cutoff=0.45):  # nm
    hydro_res = ["ALA", "VAL", "LEU", "ILE", "MET", "PHE", "TRP", "PRO"]
    hydro_atoms = traj.topology.select(" or ".join([f"resname {r}" for r in hydro_res]))
    pairs = [
        [i, j]
        for i in hydro_atoms
        for j in hydro_atoms
        if i < j and traj.topology.atom(i).residue.index != traj.topology.atom(j).residue.index
    ]
    if not pairs:
        return set()

    distances = md.compute_distances(traj, pairs)[0]
    contact_set = {
        tuple(sorted((
            traj.topology.atom(a).residue.index,
            traj.topology.atom(b).residue.index
        )))
        for (a, b), d in zip(pairs, distances)
        if d < cutoff
    }
    return contact_set

# === Run interaction detection ===
interactions = {}
for label, traj in [("ligand", traj_ligand), ("only", traj_only)]:
    print(f"\nProcessing {label.upper()} initial frame...")
    interactions[label] = {
        "salt_bridges": get_salt_bridges(traj),
        "h_bonds": get_hydrogen_bonds(traj),
        "hydrophobics": get_hydrophobic_contacts(traj)
    }

# === Compare sets ===
def compare_sets(set1, set2):
    return set1 & set2, set1 - set2, set2 - set1

# === Report generation ===
lines = []
for kind in ["salt_bridges", "h_bonds", "hydrophobics"]:
    common, ligand_only, only_only = compare_sets(
        interactions["ligand"][kind],
        interactions["only"][kind]
    )
    lines.append(f"\n--- {kind.replace('_', ' ').title()} ---")
    lines.append(f"Common: {sorted(common)}")
    lines.append(f"Ligand only: {sorted(ligand_only)}")
    lines.append(f"Unbound only: {sorted(only_only)}")

elapsed = time.time() - start_time
lines.append(f"\nExecution time: {elapsed:.2f} seconds")

# === Save to file ===
output_path = os.path.join(tables_dir, "interaction_comparison.txt")
with open(output_path, "w") as f:
    f.write("\n".join(lines))

print(f"\nDone in {elapsed:.2f} seconds. Results saved to {output_path}")
