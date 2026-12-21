# Task 04 – Public Dataset Analysis

## Project Title
Differential Gene Expression Analysis of Type 2 Diabetic and Non-Diabetic Human Pancreatic Islets

## Dataset Information
- **Dataset ID:** GSE25724
- **Source:** NCBI Gene Expression Omnibus (GEO)
- **Organism:** Homo sapiens
- **Platform:** GPL96 – Affymetrix Human Genome U133A Array
- **Total Samples:** 13
- **Non-diabetic Samples:** 7
- **Type 2 diabetic Samples:** 6

## Objective
To identify significant differences in gene expression between Type 2 diabetic and non-diabetic human pancreatic islet samples.

## Tools Used
- NCBI GEO2R
- Python
- Pandas
- Microsoft Excel

## Analysis Methodology
1. Selected the GSE25724 dataset from NCBI GEO.
2. Divided the samples into non-diabetic and Type 2 diabetic groups.
3. Performed differential gene expression analysis using GEO2R.
4. Downloaded the complete GEO2R results table.
5. Used Python and Pandas to filter probes with adjusted p-values below 0.05.
6. Summarised positive and negative log fold-change values.
7. Prepared visualisations and biological interpretation.

## Results
- Total probes analysed: 22,283
- Significant probes: 5,947
- Positive logFC probes: 2,453
- Negative logFC probes: 3,494

## Visualisations
- Volcano Plot
- MA Plot
- Box Plot
- Expression Density Plot
- Adjusted P-value Counts

## Biological Interpretation
The analysis identified differences in gene-expression patterns between diabetic and non-diabetic pancreatic islet samples. Notable genes included SYBU, FUT6, SERBP1, MFN1, IAPP, UQCRC2 and PRDX4.

## Limitations
- Small sample size.
- Possible confounding factors.
- Microarray probe annotation limitations.
- Findings show associations, not causation.
- Independent validation is required.

## Project Files
- `GSE25724.top.table.tsv`
- `analyze_geo2r.py`
- `significant_genes.csv`
- `analysis_summary.txt`
- `GEO2R_Statistical_Analysis.xlsx`
- `biological_interpretation.txt`
- `limitations.txt`
- Five GEO2R plot images

## Conclusion
This project demonstrates the use of public gene-expression data, differential expression analysis and Python-based statistical result processing to investigate gene-expression differences associated with Type 2 diabetes.
