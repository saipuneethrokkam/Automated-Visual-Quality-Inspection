
from pathlib import Path
import shutil
import csv

# --------------------------------------------------
# 1. Define project directories
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent

RAW_DIR = PROJECT_DIR / "dataset" / "raw"
COMBINED_DIR = PROJECT_DIR / "dataset" / "combined"

GOOD_DIR = COMBINED_DIR / "good"
DEFECTIVE_DIR = COMBINED_DIR / "defective"

REPORT_DIR = PROJECT_DIR / "reports"

# --------------------------------------------------
# 2. Create output directories
# --------------------------------------------------

GOOD_DIR.mkdir(parents=True, exist_ok=True)
DEFECTIVE_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 3. Supported image formats
# --------------------------------------------------

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".bmp"}

# --------------------------------------------------
# 4. Store image information for CSV
# --------------------------------------------------

records = []

# --------------------------------------------------
# 5. Copy good images
# --------------------------------------------------

for category_dir in sorted(RAW_DIR.iterdir()):

    if not category_dir.is_dir():
        continue

    category = category_dir.name

    good_sources = [
        category_dir / "train" / "good",
        category_dir / "test" / "good"
    ]

    for source_dir in good_sources:

        if not source_dir.exists():
            continue

        for image_path in sorted(source_dir.iterdir()):

            if not image_path.is_file():
                continue

            if image_path.suffix.lower() not in IMAGE_EXTENSIONS:
                continue

            destination_name = (
                f"{category}_{source_dir.parent.name}_{image_path.name}"
            )

            destination_path = GOOD_DIR / destination_name

            if destination_path.exists():
                raise FileExistsError(destination_path)

            shutil.copy2(image_path, destination_path)

            records.append({
                "filename": destination_name,
                "category": category,
                "label": "good",
                "source_path": str(image_path.relative_to(PROJECT_DIR))
            })

# --------------------------------------------------
# 6. Copy defective images
# --------------------------------------------------

for category_dir in sorted(RAW_DIR.iterdir()):

    if not category_dir.is_dir():
        continue

    category = category_dir.name

    test_dir = category_dir / "test"

    if not test_dir.exists():
        continue

    for defect_dir in sorted(test_dir.iterdir()):

        if not defect_dir.is_dir():
            continue

        if defect_dir.name == "good":
            continue

        for image_path in sorted(defect_dir.iterdir()):

            if not image_path.is_file():
                continue

            if image_path.suffix.lower() not in IMAGE_EXTENSIONS:
                continue

            destination_name = (
                f"{category}_{defect_dir.name}_{image_path.name}"
            )

            destination_path = DEFECTIVE_DIR / destination_name

            if destination_path.exists():
                raise FileExistsError(destination_path)

            shutil.copy2(image_path, destination_path)

            records.append({
                "filename": destination_name,
                "category": category,
                "label": "defective",
                "source_path": str(image_path.relative_to(PROJECT_DIR))
            })

# --------------------------------------------------
# 7. Create dataset metadata CSV
# --------------------------------------------------

csv_path = REPORT_DIR / "dataset_metadata.csv"

with open(csv_path, "w", newline="", encoding="utf-8") as csv_file:

    fieldnames = [
        "filename",
        "category",
        "label",
        "source_path"
    ]

    writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(records)

# --------------------------------------------------
# 8. Display final counts
# --------------------------------------------------

good_count = sum(1 for p in GOOD_DIR.iterdir() if p.is_file())
defective_count = sum(1 for p in DEFECTIVE_DIR.iterdir() if p.is_file())

print("\nDATASET COMBINATION COMPLETED")
print("--------------------------------")
print(f"Good images      : {good_count}")
print(f"Defective images : {defective_count}")
print(f"Total images     : {good_count + defective_count}")
print("--------------------------------")
print(f"Metadata saved   : {csv_path}")
