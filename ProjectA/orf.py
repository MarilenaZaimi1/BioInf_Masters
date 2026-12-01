import sys

# ASSUMPTIONS
# The only start codon considered is ATG.
# The stop codons are TAA, TAG and TGA.

def is_valid_dna(s):
    for ch in s.upper():
        if ch not in "ACGT":
            return False
    return True

def find_orfs(s):
    s = s.upper()
    found = []
    stop = ["TAG", "TGA", "TAA"]
    for i in range(len(s) - 5):
        if s[i:i+3] == "ATG":
            for j in range(i+3, len(s)-2, 3):
                if s[j:j+3] in stop:
                    found.append((i+1, j+3))
                    break
    return found

seq_counter = 0
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    seq_counter += 1
    if not is_valid_dna(line):
        print("Sequence", seq_counter, ": invalid characters")
        continue
    result = find_orfs(line)
    if result:
        for start, end in result:
            print("Sequence", seq_counter, ": ORF from", start, "to", end)
    else:
        print("Sequence", seq_counter, ": No encoding sequence")
