import mdtraj as md
import itertools
import os

root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
structures_dir = os.path.join(root_dir, "data", "structures")

def find_salt_bridges(pdb_path, cutoff=0.4):
    traj = md.load(pdb_path)
    topology = traj.topology

    # Define acidic and basic residue names
    acidic = ['ASP', 'GLU']
    basic = ['ARG', 'LYS', 'HIS']

    # Get acidic O atoms (OD1, OD2, OE1, OE2)
    acidic_atoms = [a for a in topology.atoms 
                    if a.residue.name in acidic and a.name.startswith('O')]

    # Get basic N atoms (NH1, NH2, NZ, ND1, etc.)
    basic_atoms = [a for a in topology.atoms 
                   if a.residue.name in basic and a.name.startswith('N')]

    # Form atom pairs: (acidic O, basic N)
    pairs = [(a.index, b.index) for a, b in itertools.product(acidic_atoms, basic_atoms)]

    # Compute distances
    distances = md.compute_distances(traj, pairs)

    # Find pairs within cutoff
    bridge_indices = set()
    for i, (d, (a_idx, b_idx)) in enumerate(zip(distances[0], pairs)):
        if d <= cutoff:
            a_res = topology.atom(a_idx).residue
            b_res = topology.atom(b_idx).residue
            bridge_indices.add((a_res.index, b_res.index))  # or use (str(a_res), str(b_res)) for full names

    return bridge_indices


# --- Load both PDBs ---
salt_bridges_1 = find_salt_bridges(os.path.join(structures_dir, "gr_ligand.pdb"))
salt_bridges_2 = find_salt_bridges(os.path.join(structures_dir, "gr_only.pdb"))

# --- Compare ---
common = salt_bridges_1 & salt_bridges_2
only_in_1 = salt_bridges_1 - salt_bridges_2
only_in_2 = salt_bridges_2 - salt_bridges_1

# --- Report ---
print("✅ Common Salt Bridges:")
for a, b in common:
    print(f"Receptor: {a} — Ligand: {b}")

print("\n🔹 Unique to bound structure:")
for a, b in only_in_1:
    print(f"{a} — {b}")

print("\n🔹 Unique to unbound structure:")
for a, b in only_in_2:
    print(f"{a} — {b}")
