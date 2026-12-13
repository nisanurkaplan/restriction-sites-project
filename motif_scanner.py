from fasta_tools import read_fasta
from motifs import find_sites
from strands import find_minus_strand_sites

ENZYMES = {
    "EcoRI": "GAATTC",
    "BamHI": "GGATCC",
    "HindIII": "AAGCTT",
    "HincII": "GTYRAC",
    "HinfI": "GANTC",
}

def scan_sequences(fasta_file, output_file):
    """Reads a FASTA file, finds restriction sites on both strands, and writes hits to a TSV file."""
    sequences = read_fasta(fasta_file)

    with open(output_file, "w", encoding="utf-8") as out:
        out.write("sequence_name\tenzyme\tstrand\tposition\n")

        for seq_name, seq in sequences.items():
            for enzyme, motif in ENZYMES.items():
                for pos in find_sites(seq, motif):
                    out.write(f"{seq_name}\t{enzyme}\t+\t{pos}\n")

                for pos in find_minus_strand_sites(seq, motif):
                    out.write(f"{seq_name}\t{enzyme}\t-\t{pos}\n")

# Test call at the bottom of the file
if __name__ == "__main__":
    scan_sequences("sequences.fasta", "results.tsv")

