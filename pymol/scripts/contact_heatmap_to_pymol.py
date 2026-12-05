import os
import argparse
import re

root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

# ========== Argument Parser ==========
parser = argparse.ArgumentParser(description="Generate PyMOL coloring script from contact delta values.")
parser.add_argument("--pdb", required=True, help="Path to the reference PDB file (e.g., data/structures/gr_ligand.pdb)")
parser.add_argument("--table", required=True, help="Path to contact delta table (e.g., data/tables/significant_long_range_pairs_with_signs.txt)")
parser.add_argument("--output", default=os.path.join(root_dir, "data", "structures", "contact_diff"), help="Output prefix for the B-factor PDB (default: data/structures/contact_diff in the repository)")
parser.add_argument("--pml-output", default=os.path.join(root_dir, "pymol", "scripts", "color_contact_change.pml"), help="Output PML path (default: pymol/scripts/color_contact_change.pml in the repository)")
args = parser.parse_args()

pdb_path = args.pdb
table_path = args.table
output_prefix = args.output
bfactor_pdb_path = output_prefix + "_bfactor.pdb"
pymol_script_path = args.pml_output
os.makedirs(os.path.dirname(os.path.abspath(bfactor_pdb_path)), exist_ok=True)
os.makedirs(os.path.dirname(os.path.abspath(pymol_script_path)), exist_ok=True)

# PML scripts are launched with the repository root as PyMOL's working directory.
try:
    pymol_load_path = os.path.relpath(os.path.abspath(bfactor_pdb_path), root_dir)
except ValueError:  # A user-supplied output may be on a different Windows drive.
    pymol_load_path = os.path.abspath(bfactor_pdb_path)
pymol_load_path = pymol_load_path.replace(os.sep, "/")

# ========== Load Contact Table ==========
residue_scores = {}
with open(table_path) as f:
    header = f.readline()
    for line in f:
        cols = line.strip().split('\t')
        if len(cols) < 7:
            continue
        try:
            delta = float(cols[2])
            labels = [cols[5], cols[6]]  # label1 and label2
            for label in labels:
                match = re.match(r"([A-Z]+)(\d+)_chain(\d+)", label)
                if match:
                    resname, resnum, chain_index = match.groups()
                    chain_id = chr(ord('B') + int(chain_index))  # Convert 0 → 'A', 1 → 'B', etc.
                    key = (chain_id, int(resnum))

                    if key not in residue_scores:
                        residue_scores[key] = delta  # only assign once
                else:
                    print(f"Warning: could not parse label '{label}'")



        except Exception as e:
            print(f"Error parsing line: {line}\n{e}")

if not residue_scores:
    print("⚠️ No residue scores parsed. Check table format and label parsing.")
    exit(1)

# ========== Normalize Function ==========
def normalize(value, maxabs):
    return max(-1.0, min(1.0, value / maxabs))

# ========== Write PDB with B-factor ==========
with open(pdb_path) as f_in, open(bfactor_pdb_path, "w") as f_out:
    maxabs = max(abs(v) for v in residue_scores.values())
    for line in f_in:
        if line.startswith("ATOM") or line.startswith("HETATM"):
            chain_id = line[21]
            res_seq = int(line[22:26].strip())
            delta = residue_scores.get((chain_id, res_seq), 0.0)
            f_out.write(line[:60] + f"{abs(delta):6.2f}" + line[66:])
        else:
            f_out.write(line)

# ========== Write PyMOL Coloring Script ==========
with open(pymol_script_path, "w") as f:
    f.write("# Run from the repository root.\n")
    f.write("reinitialize\n")
    f.write(f'load "{pymol_load_path}"\n')
    f.write("hide everything\nshow cartoon\n")
    f.write("bg_color white\nset cartoon_transparency, 0.15\n")

    maxabs = max(abs(v) for v in residue_scores.values())
    colored_residues = set()

    for (chain_id, res_seq), delta in residue_scores.items():
        if (chain_id, res_seq) in colored_residues:
            continue  # skip if already colored

        norm = normalize(delta, maxabs)
        intensity = abs(norm)

        if norm > 0:
            r, g, b = intensity, 1.0 - intensity, 1.0 - intensity  # red → white
        elif norm < 0:
            r, g, b = 1.0 - intensity, 1.0 - intensity, intensity  # blue → white
        else:
            r = g = b = 1.0  # white

        color_name = f"res_{chain_id}_{res_seq}"
        f.write(f"set_color {color_name}, [{r:.3f}, {g:.3f}, {b:.3f}]\n")
        f.write(f"color {color_name}, chain {chain_id} and resi {res_seq}\n")

        colored_residues.add((chain_id, res_seq))


print(f"\n✅ Generated files:\n- {bfactor_pdb_path}\n- {pymol_script_path}")
