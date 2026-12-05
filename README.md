# Molecular simulation analyses

## Layout

- `scripts/mindist/`: minimum-distance plots and the existing combined RMSF plot.
- `scripts/contacts_heatmap/`: contact, interaction, and residue-matching analyses.
  The renamed `plot_rmsf_bound.py` and `plot_rmsf_unbound.py` remain here to follow
  the requested layout; they display RMSF plots without saving figures.
- `scripts/angles_rmsf/`: PyMOL angle extraction and angle comparison plotting.
- `pymol/scripts/`: PyMOL commands and script generators; `pymol_helpers.py`
  replaces the old local `pymol.py` to avoid shadowing the installed PyMOL module.
- `pymol/sessions/`: preserved PyMOL sessions.
- `data/structures/`: PDBs, the extensionless `4l6r` file, and residue lists.
- `data/xvg/`: minimum-distance and RMSF inputs.
- `data/tables/`: CSV and TXT analysis inputs/outputs.
- `results/mindist/`, `results/contacts_heatmap/`, and
  `results/structure_angles/`: figures grouped by topic.
- `src/`: the two original XTC trajectories, left in place.

Python scripts derive default repository paths from their own locations, not the
working directory. Calculations and scientific parameters are unchanged.
See `data/duplicate_manifest.md` for preserved alternate copies and the two
unclassified figures. Existing sessions were moved without opening or rewriting
them; any embedded external paths have not been inspected or updated.

## Running Python analyses

Use an environment containing the project's existing dependencies (listed in
`requirements.txt`). For example, from the repository root:

```powershell
python scripts/mindist/plotmindistblues.py
python scripts/mindist/plotmindist_residues.py
python scripts/mindist/combinedgraphs.py
python scripts/contacts_heatmap/plot_heatmap.py
python scripts/angles_rmsf/plot_angles.py
```

The angle extraction scripts and `exportResidues.py` require PyMOL. Load the
appropriate structures/trajectory states first, then use PyMOL's `run` command.
Angle extraction still expects objects named `gr_ligand` or `gr_only`, with the
original residue and chain selections. Residue export uses the currently loaded
polymer selection and defaults to `data/structures/6x18_list.txt`.

## PyMOL working-directory convention

Set PyMOL's working directory to the repository root before executing PML files:

```text
@pymol/scripts/color_contact_change.pml
@pymol/scripts/contact_difference_dashes.pml
```

The contact coloring generator can be invoked from the repository root:

```powershell
python pymol/scripts/contact_heatmap_to_pymol.py --pdb data/structures/gr_ligand.pdb --table data/tables/significant_long_range_pairs_with_signs.txt
```

It defaults to writing `data/structures/contact_diff_bfactor.pdb` and
`pymol/scripts/color_contact_change.pml`. `--output` overrides the PDB prefix;
`--pml-output` overrides the PML destination. Explicit CLI paths are interpreted
relative to the caller's working directory. Generated PML structure references
are relative to the repository root, with an absolute-path fallback for an
output on another Windows drive. Rerunning analyses may overwrite their normal
outputs; duplicate-marked alternate files are not used as output targets.