import mdtraj as md
import numpy as np
import os
import itertools
import time
from scipy.linalg import expm

def run_analysis():
    # ========== Timer Start ==========
    start_time = time.time()

    # ========== Paths ==========
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    src_dir = os.path.join(base_dir, "src")
    ref_path = os.path.join(src_dir, "gr_only.pdb")      # 6X18
    target_path = os.path.join(src_dir, "4l6r.pdb")       # 4L6R

    # ========== Load Structures ==========
    ref = md.load(ref_path)
    target = md.load(target_path)
    protein_ref = ref.atom_slice(ref.topology.select("protein"))
    protein_target = target.atom_slice(target.topology.select("protein"))

    # ========== Residue Filtering ==========
    def slice_by_resSeq_range(traj, start_resSeq, end_resSeq):
        atom_indices = [atom.index for atom in traj.topology.atoms
                        if start_resSeq <= atom.residue.resSeq <= end_resSeq]
        return traj.atom_slice(atom_indices)

    protein_ref = slice_by_resSeq_range(protein_ref, 117, 423)
    protein_target = slice_by_resSeq_range(protein_target, 123, 429)

    # ========== Residue Map ==========
    def get_resSeq_index_map(traj):
        mapping = {}
        index = 0
        for res in traj.topology.residues:
            if res.is_protein and res.resSeq not in mapping:
                mapping[res.resSeq] = index
                index += 1
        return mapping

    ref_res_map = get_resSeq_index_map(protein_ref)
    target_res_map = get_resSeq_index_map(protein_target)

    # ========== Interaction Extraction ==========
    def extract_interactions(traj, res_map, freq_threshold=0.3, distance_cutoff=0.5):
        top = traj.topology

        print("  Extracting hydrogen bonds...")
        hbond_raw = md.baker_hubbard(traj, freq=freq_threshold)
        hbonds = set()
        for i, (d, _, a) in enumerate(hbond_raw):
            if i % max(1, len(hbond_raw) // 100) == 0:
                print(f"    H-bonds: {(i / len(hbond_raw)) * 100:.1f}%")
            donor_res = top.atom(d).residue.resSeq
            acceptor_res = top.atom(a).residue.resSeq
            if donor_res in res_map and acceptor_res in res_map:
                hbonds.add((res_map[donor_res], res_map[acceptor_res]))

        print("  Extracting salt bridges...")
        acidic = top.select("resname ASP GLU and name OD1 OD2 OE1 OE2")
        basic = top.select("resname ARG LYS and name NH1 NH2 NZ")
        salt_pairs = [(a, b) for a in acidic for b in basic]
        bridges = set()
        if salt_pairs:
            dists = md.compute_distances(traj, salt_pairs)
            for idx, (a, b) in enumerate(salt_pairs):
                if idx % max(1, len(salt_pairs) // 100) == 0:
                    print(f"    Salt bridges: {(idx / len(salt_pairs)) * 100:.1f}%")
                res1 = top.atom(a).residue.resSeq
                res2 = top.atom(b).residue.resSeq
                if res1 in res_map and res2 in res_map:
                    if (dists[:, idx] < 0.4).mean() > freq_threshold:
                        bridges.add((res_map[res1], res_map[res2]))

        print("  Extracting hydrophobic contacts...")
        hydro = top.select("resname ALA VAL LEU ILE MET PHE TRP PRO TYR")
        hydropairs = [(i, j) for i in hydro for j in hydro if i < j]
        hydros = set()
        if hydropairs:
            dists = md.compute_distances(traj, hydropairs)
            for idx, (i, j) in enumerate(hydropairs):
                if idx % max(1, len(hydropairs) // 100) == 0:
                    print(f"    Hydrophobic: {(idx / len(hydropairs)) * 100:.1f}%")
                res1 = top.atom(i).residue.resSeq
                res2 = top.atom(j).residue.resSeq
                if res1 in res_map and res2 in res_map:
                    if (dists[:, idx] < distance_cutoff).mean() > freq_threshold:
                        hydros.add((res_map[res1], res_map[res2]))

        return {
            "Hydrogen Bonds": hbonds,
            "Salt Bridges": bridges,
            "Hydrophobic Contacts": hydros
        }

    print("Extracting interactions for 6X18...")
    ref_interactions = extract_interactions(protein_ref, ref_res_map)

    print("Extracting interactions for 4L6R...")
    target_interactions = extract_interactions(protein_target, target_res_map)

        # ========== Save to Text File ==========
    out_path = os.path.join(base_dir, "interactions_summary.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        for interaction_type in ref_interactions:
            ref_set = ref_interactions[interaction_type]
            target_set = target_interactions[interaction_type]
            only_ref = ref_set - target_set
            only_target = target_set - ref_set
            shared = ref_set & target_set

            f.write(f"\n=== {interaction_type} ===\n")

            f.write(f"\nOnly in 6X18 ({len(only_ref)}):\n")
            for pair in sorted(only_ref):
                f.write(f"  {pair[0]} - {pair[1]}\n")

            f.write(f"\nOnly in 4L6R ({len(only_target)}):\n")
            for pair in sorted(only_target):
                f.write(f"  {pair[0]} - {pair[1]}\n")

            f.write(f"\nShared ({len(shared)}):\n")
            for pair in sorted(shared):
                f.write(f"  {pair[0]} - {pair[1]}\n")

    # ========== Timer End ==========
    end_time = time.time()
    print(f"\nDone in {end_time - start_time:.2f} seconds.")

    return ref_interactions, target_interactions

# === Run ===
ref_interactions, target_interactions = run_analysis()
