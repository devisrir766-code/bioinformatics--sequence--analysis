import csv
from pathlib import Path

# PARAMETERS
FASTA_FILE = "Human_mitochondrial.fasta"
BLAST_FILE = "BLAST_Hit_Table.csv"
OUTPUT_DIR = Path("pipeline_output")


# STEP 1: Create output folder
OUTPUT_DIR.mkdir(exist_ok=True)
print("Step 1: Output folder created")


# STEP 2: Read FASTA file
sequences = {}

with open(FASTA_FILE, "r") as file:
    sequence_name = None

    for line in file:
        line = line.strip()

        if not line:
            continue

        if line.startswith(">"):
            sequence_name = line[1:]
            sequences[sequence_name] = ""
        else:
            sequences[sequence_name] += line.upper()

print("Step 2: FASTA file loaded")


# STEP 3: Calculate sequence statistics
stats_file = OUTPUT_DIR / "sequence_statistics.csv"

with open(stats_file, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Sequence Name", "Length", "GC Content",
        "A", "T", "G", "C", "N"
    ])

    for name, sequence in sequences.items():
        length = len(sequence)

        if length == 0:
            continue

        a = sequence.count("A")
        t = sequence.count("T")
        g = sequence.count("G")
        c = sequence.count("C")
        n = sequence.count("N")

        gc = ((g + c) / length) * 100

        writer.writerow([
            name, length, round(gc, 2),
            a, t, g, c, n
        ])

print("Step 3: Sequence statistics saved")


# STEP 4: Process BLAST results
blast_output = OUTPUT_DIR / "blast_results_copy.csv"

with open(BLAST_FILE, "r", newline="") as source:
    reader = csv.DictReader(source)
    rows = list(reader)
    headers = reader.fieldnames

if headers:
    with open(blast_output, "w", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)

print("Step 4: BLAST results processed")


# STEP 5: Generate pipeline report
report_file = OUTPUT_DIR / "pipeline_report.txt"

with open(report_file, "w") as report:
    report.write("BIOINFORMATICS ANALYSIS PIPELINE\n")
    report.write("--------------------------------\n")
    report.write(f"Sequences analysed: {len(sequences)}\n")
    report.write(f"BLAST records processed: {len(rows)}\n")
    report.write("Pipeline completed successfully.\n")

print("Step 5: Pipeline report generated")
print("\nPIPELINE COMPLETED SUCCESSFULLY!")
