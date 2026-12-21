# 🔍 Automated Visual Quality Inspection System

A preprocessing pipeline that transforms raw industrial product images into a clean, standardized dataset for automated visual defect classification.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Pillow](https://img.shields.io/badge/Image%20Processing-Pillow-orange)
![NumPy](https://img.shields.io/badge/NumPy-Numerical%20Computing-blue)
![Jupyter](https://img.shields.io/badge/Environment-Jupyter-orange)
![Dataset](https://img.shields.io/badge/Dataset-MVTec%20AD-green)
![Status](https://img.shields.io/badge/Preprocessing-Completed-brightgreen)

## 📑 Table of Contents

- [Overview](#-overview)
- [Dataset](#-dataset)
- [Tech Stack](#️-tech-stack)
- [Preprocessing Pipeline](#️-preprocessing-pipeline)
- [Results](#-results)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Verifying the Preprocessing](#-verifying-the-preprocessing)
- [Roadmap](#️-roadmap)
- [Project Status](#-project-status)

## 🎯 Overview

Manufacturing industries need to identify defective products accurately and consistently to maintain product quality.

This project builds the data preparation foundation for an Automated Visual Quality Inspection System using Python and Computer Vision techniques.

The goal is to create a reliable and reproducible preprocessing pipeline that combines industrial product images, identifies good and defective samples, and prepares standardized images for future deep learning-based defect classification.

## 🗂 Dataset

This project uses the **MVTec Anomaly Detection (MVTec AD)** dataset, containing defect-free and defective images from multiple industrial product categories.

**Total categories: 15**

| Product Categories | Product Categories | Product Categories |
|---|---|---|
| 🍾 Bottle | 🔌 Cable | 💊 Capsule |
| 🧶 Carpet | #️⃣ Grid | 🌰 Hazelnut |
| 🟫 Leather | 🔩 Metal Nut | 💊 Pill |
| 🪛 Screw | 🔲 Tile | 🪥 Toothbrush |
| 🔌 Transistor | 🪵 Wood | 🤐 Zipper |

### Structure of the Original Dataset

| Folder | Contents |
|---|---|
| `train/good` | Defect-free training images |
| `test/good` | Defect-free testing images |
| `test/<defect_type>` | Images containing defects |
| `ground_truth/<defect_type>` | Pixel-level defect masks |

### Combined Dataset

Images from all 15 categories are combined into two classes:

- `good/` – Defect-free product images.
- `defective/` – Product images containing defects.

| Class | Images |
|---|---:|
| Good | 4,062 |
| Defective | 1,258 |
| **Total** | **5,320** |

## 🛠 Tech Stack

| Purpose | Tools |
|---|---|
| Programming Language | Python 3.11 |
| Image Processing | Pillow (PIL) |
| Numerical Computing | NumPy |
| Data Analysis | Pandas |
| Data Visualization | Matplotlib |
| Machine Learning Utilities | Scikit-learn |
| Development Environment | Jupyter Notebook, Visual Studio Code |
| Version Control | Git & GitHub |

## ⚙️ Preprocessing Pipeline

The complete workflow is organized into three Jupyter notebooks, supported by Python scripts.

### 1️⃣ Dataset Inspection and Analysis

- Identify and verify all 15 product categories.
- Count good and defective images.
- Combine images from different categories.
- Generate dataset metadata.
- Analyze class distribution.
- Visualize category-wise image counts.
- Identify class imbalance.

### 2️⃣ Dataset Splitting

The combined dataset is divided into three subsets using stratified sampling.

| Set | Share | Images |
|---|---:|---:|
| Training | 70% | 3,724 |
| Validation | 15% | 798 |
| Testing | 15% | 798 |
| **Total** | **100%** | **5,320** |

- Random state: `42`
- Stratification based on class labels.
- Class distribution maintained across all subsets.
- All 15 product categories represented in each split.
- Original combined images are preserved.

### 3️⃣ Image Resizing

Every image is resized to a fixed resolution to ensure consistency.

| Parameter | Configuration |
|---|---|
| Target Resolution | 256 × 256 |
| Resampling Method | LANCZOS |
| Output Format | PNG |
| Color Mode | RGB |

### 4️⃣ Image Preprocessing and Normalization

- Load images from training, validation, and testing directories.
- Convert grayscale and other supported image modes into RGB.
- Resize images to 256 × 256.
- Demonstrate pixel normalization using NumPy.
- Convert pixel values from 0–255 to 0–1 in the sample NumPy array.

Normalization formula:

```python
normalized_image = image_array.astype("float32") / 255.0
```

**Note:** Normalization is demonstrated on a sample image. Processed PNG images remain RGB `uint8` files on disk.

### 5️⃣ Dataset Verification

- Verify that all processed images are readable.
- Check image dimensions.
- Verify RGB color mode.
- Count images in each split and class.
- Identify corrupted or incorrectly processed images.
- Confirm that no processing errors occurred.

## 📊 Results

All 15 product categories were successfully combined, split, and preprocessed.

### Dataset Distribution

| Dataset | Good | Defective | Total |
|---|---:|---:|---:|
| Training | 2,843 | 881 | 3,724 |
| Validation | 610 | 188 | 798 |
| Testing | 609 | 189 | 798 |
| **Total** | **4,062** | **1,258** | **5,320** |

### Image Preprocessing Results

| Check | Result |
|---|---|
| Total processed images | 5,320 |
| Image dimensions | 256 × 256 |
| Color format | RGB |
| Processing errors | 0 |
| Verification errors | 0 |
| Categories processed | 15 |

**Final verification:** All 5,320 processed images passed the verification checks.

## 📁 Project Structure

```text
Quality_inspection/
│
├── dataset/
│   ├── raw/                       # Original MVTec AD dataset
│   │
│   ├── combined/
│   │   ├── good/
│   │   └── defective/
│   │
│   ├── split/
│   │   ├── train/
│   │   ├── validation/
│   │   └── test/
│   │
│   └── processed/
│       ├── train/
│       │   ├── good/
│       │   └── defective/
│       ├── validation/
│       │   ├── good/
│       │   └── defective/
│       └── test/
│           ├── good/
│           └── defective/
│
├── notebooks/
│   ├── 01_dataset_analysis.ipynb
│   ├── 02_dataset_splitting.ipynb
│   └── 03_image_preprocessing.ipynb
│
├── scripts/
│   ├── combine_dataset.py
│   ├── dataset_analysis.py
│   ├── split_dataset.py
│   └── verify_split.py
│
├── reports/
│   ├── dataset_metadata.csv
│   ├── dataset_analysis.csv
│   ├── train_metadata.csv
│   ├── validation_metadata.csv
│   └── test_metadata.csv
│
├── .gitignore
├── README.md
└── requirements.txt
```

`dataset/` and `.venv/` are excluded from GitHub because of their large storage requirements. The notebooks, scripts, reports, and project documentation are tracked in Git.

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/saipuneethrokkam/Automated-Visual-Quality-Inspection.git

cd Automated-Visual-Quality-Inspection
```

### 2. Create a Virtual Environment

```powershell
py -3.11 -m venv .venv
```

Activate the environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Download the Dataset

Download the MVTec AD dataset from its official source.

Extract the 15 category folders into:

```text
dataset/raw/
```

### 5. Run the Notebooks

Open the project in Visual Studio Code and select the `Python (Quality Inspection)` Jupyter kernel.

Execute the notebooks in the following order:

```text
01_dataset_analysis.ipynb
02_dataset_splitting.ipynb
03_image_preprocessing.ipynb
```

## ✅ Verifying the Preprocessing

Want to verify whether the images were successfully preprocessed? Check these three things.

### 1. Check the Processed Directories

Run the following commands in Windows PowerShell:

```powershell
Get-ChildItem dataset/processed/train
Get-ChildItem dataset/processed/validation
Get-ChildItem dataset/processed/test
```

### 2. Verify Image Dimensions and Color Mode

```python
from pathlib import Path
from PIL import Image

processed_dir = Path("dataset/processed")

total_images = 0
errors = 0

for image_path in processed_dir.rglob("*.png"):
    try:
        with Image.open(image_path) as image:
            assert image.size == (256, 256)
            assert image.mode == "RGB"
            total_images += 1
    except Exception as error:
        errors += 1
        print(image_path, error)

print("Total images:", total_images)
print("Verification errors:", errors)
```

### 3. Check Pixel Normalization

```python
import numpy as np
from pathlib import Path
from PIL import Image

image_path = next(
    Path("dataset/processed/train/good").iterdir()
)

image = Image.open(image_path).convert("RGB")
image_array = np.array(image)

normalized_image = image_array.astype("float32") / 255.0

print("Image shape:", normalized_image.shape)
print("Data type:", normalized_image.dtype)
print("Minimum value:", normalized_image.min())
print("Maximum value:", normalized_image.max())
```

### Expected Output

| Check | Expected |
|---|---|
| Image shape | `(256, 256, 3)` |
| Normalized data type | `float32` |
| Minimum pixel value | ≥ 0.0 |
| Maximum pixel value | ≤ 1.0 |
| Processed image format | RGB PNG |

If all images have the expected dimensions and color mode, and the sample normalized array has values between 0 and 1, the preprocessing checks are successful.

## 🗺 Roadmap

- [x] Dataset inspection
- [x] Processing of all 15 categories
- [x] Good and defective image organization
- [x] Dataset analysis
- [x] Dataset splitting
- [x] Image resizing
- [x] RGB conversion
- [x] Image normalization demonstration
- [x] Dataset verification
- [ ] CNN-based defect classification
- [ ] Deep learning model training
- [ ] Model performance evaluation
- [ ] Defect localization
- [ ] Web-based quality inspection interface

## 📌 Project Status

| Stage | State |
|---|---|
| Dataset Preparation | ✅ Completed |
| Dataset Analysis | ✅ Completed |
| Dataset Splitting | ✅ Completed |
| Image Preprocessing | ✅ Completed |
| Dataset Verification | ✅ Completed |
| Model Development | 🔜 Future Work |

⭐ If you find this project useful, consider giving it a star!

**GitHub Repository:**  
https://github.com/saipuneethrokkam/Automated-Visual-Quality-Inspection
