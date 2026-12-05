# Preserved duplicate candidates

Selection uses modification time first and size as a tie-breaker. Both copies of
each pair are preserved. Only filesystem metadata was inspected; contents were
not read, compared, or hashed, so these are not asserted to be identical files.
Paths below are relative to the repository root. Times are UTC.

| Original source | Destination | Bytes | Modified (UTC) | Decision |
| --- | --- | ---: | --- | --- |
| `color_pdb.pse` | `pymol/sessions/color_pdb.pse` | 1939730 | 2025-07-17 08:31:12.9427864 | Canonical: newer |
| `src/color_pdb.pse` | `pymol/sessions/color_pdb__duplicate_from_src.pse` | 1940030 | 2025-07-16 07:50:31.6691980 | Preserved alternate: older, but 300 bytes larger |
| `graphing/contact_diff_heatmap.png` | `results/contacts_heatmap/contact_diff_heatmap.png` | 323804 | 2025-07-19 16:23:20.6486806 | Canonical: newer and larger |
| `heatmap/contact_diff_heatmap.png` | `results/contacts_heatmap/contact_diff_heatmap__duplicate_from_heatmap.png` | 301659 | 2025-07-18 15:42:04.3148709 | Preserved alternate |
| `heatmap/significant_long_range_pairs_with_signs.txt` | `data/tables/significant_long_range_pairs_with_signs.txt` | 3842 | 2025-07-15 18:43:09.2497703 | Canonical: newer and larger |
| `significant_long_range_pairs_with_signs.txt` | `data/tables/significant_long_range_pairs_with_signs__duplicate_from_root.txt` | 48 | 2025-07-15 14:45:58.6558402 | Preserved alternate |

## Unclassified figures

`image1.png` and `image2.png` were moved to
`results/structure_angles/unclassified/` without opening them. Their topics are
unknown; this is a provisional location, not a confirmed classification.