import re

# Reads a FASTA file into a {name: sequence} dictionary and reports non-ACGT sequences.
def read_fasta(filepath):
    sequences = {}
    current_name = None
    seq_chunks = []

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if current_name is not None:
                    sequences[current_name] = "".join(seq_chunks).upper()
                current_name = line[1:].split()[0]
                seq_chunks = []
            else:
                seq_chunks.append(line)

        if current_name is not None:
            sequences[current_name] = "".join(seq_chunks).upper()

    for name, seq in sequences.items():
        if not re.fullmatch(r"[ACGT]+", seq):
            print(f"Warning: {name} contains characters other than A, C, G, T.")

    return sequences

    # Test call
if __name__ == "__main__":
    test_sequences = read_fasta("sequences.fasta")
    print("Loaded sequences:", list(test_sequences.keys()))