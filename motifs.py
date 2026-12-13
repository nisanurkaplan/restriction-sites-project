import re

IUPAC = {
    'A': 'A', 'C': 'C', 'G': 'G', 'T': 'T',
    'R': '[AG]', 'Y': '[CT]', 'S': '[GC]', 'W': '[AT]',
    'K': '[GT]', 'M': '[AC]', 'B': '[CGT]', 'D': '[AGT]',
    'H': '[ACT]', 'V': '[ACG]', 'N': '[ACGT]'
}


def iupac_to_regex(motif):
    regex = ''
    for base in motif.upper():
        regex += IUPAC.get(base, base)
    return regex


def find_sites(seq, motif):
    pattern = iupac_to_regex(motif)
    sites = []
    for m in re.finditer(f'(?={pattern})', seq.upper()):
        sites.append(m.start() + 1)
    return sites

if __name__ == '__main__':
    test_seq = 'GAATTCGTCAACGGATCCGAGTCAAGAATTC'
    print('HincII (GTYRAC) sites:', find_sites(test_seq, 'GTYRAC'))
