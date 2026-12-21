
from pathlib import Path
import pandas as pd

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Metadata CSV
CSV_PATH = PROJECT_DIR / "reports" / "dataset_metadata.csv"

# Read metadata
df = pd.read_csv(CSV_PATH)

# Display overall dataset information
print("\nDATASET OVERVIEW")
print("-----------------------------")
print("Total images:", len(df))
print("Total categories:", df["category"].nunique())

# Class distribution
print("\nCLASS DISTRIBUTION")
print("-----------------------------")
print(df["label"].value_counts())

# Category-wise distribution
print("\nCATEGORY-WISE DISTRIBUTION")
print("-----------------------------")

category_summary = pd.crosstab(
    df["category"],
    df["label"]
)

print(category_summary)

# Total images per category
category_summary["Total"] = category_summary.sum(axis=1)

print("\nTOTAL IMAGES PER CATEGORY")
print("-----------------------------")
print(category_summary)

# Save analysis report
report_path = PROJECT_DIR / "reports" / "dataset_analysis.csv"

category_summary.to_csv(report_path)

print("\nAnalysis report saved:", report_path)
