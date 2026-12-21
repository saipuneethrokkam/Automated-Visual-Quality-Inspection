
from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

# --------------------------------------------------
# 1. Project paths
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

CSV_PATH = PROJECT_DIR / "reports" / "dataset_metadata.csv"

SPLIT_DIR = PROJECT_DIR / "dataset" / "split"

# --------------------------------------------------
# 2. Read metadata
# --------------------------------------------------

df = pd.read_csv(CSV_PATH)

print("Original dataset:", len(df))

# --------------------------------------------------
# 3. Split: 70% training, 30% temporary
# --------------------------------------------------

train_df, temp_df = train_test_split(
    df,
    test_size=0.30,
    random_state=42,
    stratify=df["label"]
)

# --------------------------------------------------
# 4. Split temporary: 50% validation, 50% testing
# --------------------------------------------------

val_df, test_df = train_test_split(
    temp_df,
    test_size=0.50,
    random_state=42,
    stratify=temp_df["label"]
)

# --------------------------------------------------
# 5. Create split folders
# --------------------------------------------------

for split_name in ["train", "validation", "test"]:

    for label in ["good", "defective"]:

        folder = SPLIT_DIR / split_name / label
        folder.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 6. Copy images into split folders
# --------------------------------------------------

split_data = {
    "train": train_df,
    "validation": val_df,
    "test": test_df
}

for split_name, split_df in split_data.items():

    for _, row in split_df.iterrows():

        source = (
            PROJECT_DIR / "dataset" / "combined" /
            row["label"] / row["filename"]
        )

        destination = (
            SPLIT_DIR / split_name /
            row["label"] / row["filename"]
        )

        if not source.exists():
            raise FileNotFoundError(source)

        if destination.exists():
            raise FileExistsError(destination)

        import shutil
        shutil.copy2(source, destination)

# --------------------------------------------------
# 7. Save split metadata
# --------------------------------------------------

for split_name, split_df in split_data.items():

    split_df.to_csv(
        PROJECT_DIR / "reports" /
        f"{split_name}_metadata.csv",
        index=False
    )

# --------------------------------------------------
# 8. Display split results
# --------------------------------------------------

print("\nSPLIT RESULTS")
print("-----------------------------")

for split_name, split_df in split_data.items():

    print(f"\n{split_name.upper()}")
    print("Total:", len(split_df))
    print(split_df["label"].value_counts())

print("\nDATASET SPLITTING COMPLETED")
