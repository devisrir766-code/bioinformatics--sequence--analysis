fasta_file = "Human_mitochondrial.fasta"

sequences = {}

with open(fasta_file, "r") as file:
    for line in file:
        line = line.strip()

        if not line:
            continue

        if line.startswith(">"):
            sequence_name = line[1:]
            sequences[sequence_name] = ""
        else:
            sequences[sequence_name] += line

print("DNA Sequence Analysis:")

for name, sequence in sequences.items():
    length = len(sequence)

    g_count = sequence.count("G")
    c_count = sequence.count("C")
    a_count = sequence.count("A")
    t_count = sequence.count("T")
    n_count = sequence.count("N")

    gc_content = ((g_count + c_count) / length) * 100

    print("\nSequence:", name)
    print("Length:", length)
    print("GC Content:", round(gc_content, 2), "%")
    print("A:", a_count)
    print("T:", t_count)
    print("G:", g_count)
    print("C:", c_count)
    print("N:", n_count)

