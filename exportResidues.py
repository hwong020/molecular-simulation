from pymol import cmd, stored

# Function to extract residues and save to file
def export_residues(filename="6x18_list.txt"):
    stored.residues = []

    # Use cmd.iterate when scripting outside the command line
    cmd.iterate("polymer and name CA", "stored.residues.append((int(resi), resn))")

    # Remove duplicates and sort by residue index
    stored.residues = sorted(set(stored.residues), key=lambda x: x[0])

    # Write to text file
    with open(filename, "w") as f:
        for res in stored.residues:
            f.write(f"{res[0]} {res[1]}\n")

    print(f"Residue list saved to {filename}")

# Automatically run when the script is loaded
export_residues()
