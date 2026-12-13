from motifs import find_sites


def reverse_complement(seq):
    """Return the reverse complement of a DNA sequence (supporting IUPAC codes)."""
    complement_map = {
        "A": "T",
        "T": "A",
        "C": "G",
        "G": "C",
        "R": "Y",
        "Y": "R",
        "S": "S",
        "W": "W",
        "K": "M",
        "M": "K",
        "B": "V",
        "V": "B",
        "D": "H",
        "H": "D",
        "N": "N",
    }
    cleaned = seq.upper()
    return "".join(complement_map.get(base, base) for base in reversed(cleaned))


def find_minus_strand_sites(seq, motif):
    """Search the minus strand and convert 1-based positions back to + strand coordinates."""
    seq_len = len(seq)
    rev_comp = reverse_complement(seq)
    minus_positions = find_sites(rev_comp, motif)
    # In a 1-based sequence of length L, index p on reverse complement corresponds to L - p + 1 on + strand
    plus_positions = [seq_len - pos + 1 for pos in minus_positions]
    return sorted(plus_positions)


if __name__ == "__main__":
    print(find_minus_strand_sites("GAATTCGTCAACGGATCCGAATTC", "GAATTC"))
