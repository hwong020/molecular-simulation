import os

root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
structures_dir = os.path.join(root_dir, "data", "structures")


def load_tm_region(filepath, start, end):
    indices = []
    seq = []
    with open(filepath) as f:
        for line in f:
            if not line.strip():
                continue
            parts = line.strip().split()
            if len(parts) < 2:
                continue
            idx = int(parts[0])
            aa = parts[1]
            if start <= idx <= end:
                indices.append(idx)
                seq.append(aa)
    return indices, seq


def find_fuzzy_matches(seq1, idx1, seq2, idx2, max_mismatches=2, min_length=5, max_offset=15, enforce_monotonic=True):
    matches = []
    len1, len2 = len(seq1), len(seq2)

    for offset in range(-len2 + min_length, len1 - min_length + 1):
        i1_start = max(0, offset)
        i2_start = max(0, -offset)
        max_len = min(len1 - i1_start, len2 - i2_start)

        i = 0
        while i < max_len:
            mismatches = 0
            match_len = 0

            for j in range(i, max_len):
                if seq1[i1_start + j] != seq2[i2_start + j]:
                    mismatches += 1
                if mismatches > max_mismatches:
                    break
                match_len += 1

            if match_len >= min_length:
                start1 = i1_start + i
                start2 = i2_start + i

                if start1 + match_len - 1 >= len(idx1) or start2 + match_len - 1 >= len(idx2):
                    i += 1
                    continue

                idx_start1 = idx1[start1]
                idx_start2 = idx2[start2]

                if max_offset is not None and abs(idx_start1 - idx_start2) > max_offset:
                    i += 1
                    continue

                if enforce_monotonic and (idx_start1 - idx1[0]) * (idx_start2 - idx2[0]) < 0:
                    i += 1
                    continue

                end1 = start1 + match_len - 1
                end2 = start2 + match_len - 1

                matches.append((
                    idx1[start1], idx1[end1],
                    idx2[start2], idx2[end2],
                    match_len
                ))
                i += match_len
            else:
                i += 1

    # Remove overlaps (both sequences)
    matches = sorted(matches, key=lambda x: -x[4])
    filtered = []
    used1 = set()
    used2 = set()
    for m in matches:
        range1 = set(range(m[0], m[1] + 1))
        range2 = set(range(m[2], m[3] + 1))
        if not (range1 & used1 or range2 & used2):
            filtered.append(m)
            used1.update(range1)
            used2.update(range2)

    return filtered


# Load TM segments
idx1, seq1 = load_tm_region(os.path.join(structures_dir, "4l6r_list.txt"), 126, 429)
idx2, seq2 = load_tm_region(os.path.join(structures_dir, "6x18_list.txt"), 140, 423)

# Find fuzzy matches
matches = find_fuzzy_matches(
    seq1, idx1, seq2, idx2,
    max_mismatches=2,
    min_length=5,
    max_offset=15,
    enforce_monotonic=True
)

# Print results
for start1, end1, start2, end2, length in matches:
    print(f"Match ({length} residues):")
    print(f"  4L6R: residues {start1} to {end1}")
    print(f"  6X18: residues {start2} to {end2}\n")
