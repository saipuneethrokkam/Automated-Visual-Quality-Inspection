
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
REPORT_DIR = PROJECT_DIR / "reports"

splits = ["train", "validation", "test"]

for split in splits:

    csv_path = REPORT_DIR / f"{split}_metadata.csv"
    df = pd.read_csv(csv_path)

    print(f"\n{split.upper()} CATEGORY DISTRIBUTION")
    print("--------------------------------")

    summary = pd.crosstab(
        df["category"],
        df["label"]
    )

    summary["Total"] = summary.sum(axis=1)

    print(summary)

    print("\nNumber of categories:", df["category"].nunique())
    print("Total images:", len(df))

print("\nSPLIT VERIFICATION COMPLETED")
