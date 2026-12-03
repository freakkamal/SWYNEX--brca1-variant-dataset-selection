# Swynex internship · Task 2
## Cleaning and summarizing BRCA1 variant scores

**Question.** How are the published BRCA1 function scores distributed, and which measurements are missing?

**Dataset.** MaveDB, BRCA1 SGE Normalized Scores, accession urn:mavedb:00000097-0-2. The original CSV is included in data/raw_scores.csv. Each row represents a single-nucleotide variant. Lower primary scores indicate greater disruption of BRCA1 function in this cell assay.

[Dataset](https://mavedb.org/score-sets/urn:mavedb:00000097-0-2) · [Source CSV](https://api.mavedb.org/api/v1/score-sets/urn:mavedb:00000097-0-2/scores) · [Findlay et al., Nature (2018)](https://doi.org/10.1038/s41586-018-0461-z)

**Cleaning.** The Python script trims whitespace, standardizes missing values, validates numeric scores and checks for duplicate rows, repeated identifiers and missing primary scores. It retains optional missing values as blank cells. All 3,893 records had distinct variant identifiers and valid primary scores. No records were removed.

**Results.** The mean score was −0.570 and the median was −0.218. The middle half of the scores lay between −0.913 and 0.051. Scores ranged from −5.651 to 1.307, with a sample standard deviation of 0.910. The lower end extends farther from the median than the upper end.

**Completeness.** Both primary score replicates were available for all 3,893 variants. RNA scores were available for 2,743 variants, leaving 1,150 missing. The protein and splice annotation columns were empty throughout. A missense versus synonymous comparison would require adding verified consequence annotations.

![Distribution of primary function scores](results/score_distribution.png)

## Reproduce
With Python installed, open a terminal in this folder and run:

```shell
python -m pip install pandas matplotlib
python analyze.py
```

The results folder contains the cleaned dataset, per-column missing counts, primary-score statistics and histogram.
