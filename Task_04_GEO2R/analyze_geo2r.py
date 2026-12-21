import pandas as pd

# Load GEO2R results
df = pd.read_csv("GSE25724.top.table.tsv", sep="\t")

# Identify significant probes
significant = df[df["adj.P.Val"] < 0.05].copy()

# Separate positive and negative logFC
upregulated = significant[significant["logFC"] > 0]
downregulated = significant[significant["logFC"] < 0]

# Print results
print("GEO2R DIFFERENTIAL EXPRESSION ANALYSIS")
print("-------------------------------------")
print("Total probes:", len(df))
print("Significant probes:", len(significant))
print("Positive logFC:", len(upregulated))
print("Negative logFC:", len(downregulated))

# Save significant results
significant.to_csv("significant_genes.csv", index=False)

# Save summary
with open("analysis_summary.txt", "w") as f:
    f.write("GEO2R Differential Expression Analysis\n")
    f.write("--------------------------------------\n")
    f.write(f"Total probes: {len(df)}\n")
    f.write(f"Significant probes: {len(significant)}\n")
    f.write(f"Positive logFC: {len(upregulated)}\n")
    f.write(f"Negative logFC: {len(downregulated)}\n")

print("\nAnalysis completed successfully!")