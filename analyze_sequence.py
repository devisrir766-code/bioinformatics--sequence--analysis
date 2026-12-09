
fasta_file = "sample_sequences.fasta"

sequences = {}

with open(fasta_file, "r") as file:
    for line in file:
        line = line.strip()

        if not line:
            continue

        if line.startswith(">"):
            sequence_name = line[1:]
            sequences[sequence_name] = ""

        elif sequence_name in sequences:
            sequences[sequence_name] += line

print("DNA Sequences:")
print(sequences)
