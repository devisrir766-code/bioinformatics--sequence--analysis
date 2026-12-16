# Task 03 – Scripted Analysis Pipeline

## Project Description
This project automates a multi-step Bioinformatics analysis pipeline using Python.

## Input Files
- Human_mitochondrial.fasta
- BLAST_Hit_Table.csv

## Pipeline Steps
1. Creates an output folder.
2. Reads the FASTA sequence.
3. Calculates sequence length, GC content and nucleotide counts.
4. Processes BLAST results.
5. Generates a pipeline report.

## Requirements
- Python 3

## How to Run

Download or clone the repository.

Open the project folder in PowerShell or Command Prompt.

Run:

```bash
python pipeline.py
```

## Output Files
The pipeline automatically creates a folder named `pipeline_output` containing:

- sequence_statistics.csv
- blast_results_copy.csv
- pipeline_report.txt

## Result
The complete pipeline runs using a single command.
