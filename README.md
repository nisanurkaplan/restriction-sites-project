# Restriction Site Motif Scanner

## How to Run
Ensure all four .py files (fasta_tools.py, motifs.py, strands.py, motif_scanner.py) and sequences.fasta are in the same directory, then run:

    python3 motif_scanner.py

The 1-based restriction site positions for both + and - strands will be saved to results.tsv.

## Tasks and Roles
* Member 1 (fasta_tools.py): Reads the FASTA file into a {name: sequence} dictionary and uses fullmatch to report sequences with letters other than ACGT.
* Member 2 (motifs.py): Implements iupac_to_regex() and find_sites(seq, motif) to return all overlapping 1-based positions.
* Member 3 (strands.py): Implements reverse_complement() and find_minus_strand_sites(seq, motif) converted back to 1-based + strand coordinates.
* Member 4 (motif_scanner.py, sequences.fasta, results.tsv, README.md): Combines all functions in the main program, writes results.tsv with string formatting, and writes README.md.
