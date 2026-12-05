from pymol import cmd
from math import degrees, acos
import os

root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
tables_dir = os.path.join(root_dir, "data", "tables")
os.makedirs(tables_dir, exist_ok=True)
output_path = os.path.join(tables_dir, "angle_over_time_2.csv")

angles = []

def get_angle(frame):
    cmd.frame(frame)
    v1 = cmd.get_atom_coords("gr_ligand and chain B and resi 39 and name CA")
    v2 = cmd.get_atom_coords("gr_ligand and chain B and resi 69 and name CA")
    v3 = cmd.get_atom_coords("gr_ligand and chain B and resi 88 and name CA")
    
    # Vector operations
    a = [v1[i] - v2[i] for i in range(3)]
    b = [v3[i] - v2[i] for i in range(3)]
    dot = sum(a[i]*b[i] for i in range(3))
    norm_a = sum(a[i]**2 for i in range(3))**0.5
    norm_b = sum(b[i]**2 for i in range(3))**0.5
    angle = acos(dot / (norm_a * norm_b))
    return degrees(angle)


n_frames = cmd.count_frames()
angles = []

for i in range(1, n_frames + 1):
    angle = get_angle(i)
    angles.append(angle)

# Print or save angles
for i, ang in enumerate(angles, 1):
    print(f"Frame {i}: {ang:.2f} degrees")

with open(output_path, "w") as f:
    f.write("Frame,Angle(degrees)\n")
    for i, angle in enumerate(angles, 1):
        f.write(f"{i},{angle:.2f}\n")


print(f"Saved angle measurements to {output_path}")