# 🔍 Automated Visual Quality Inspection System

A Python-based image preprocessing pipeline that transforms raw industrial product images into a clean, standardized dataset for automated defect classification.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Computer Vision](https://img.shields.io/badge/Computer%20Vision-Image%20Processing-orange)
![Dataset](https://img.shields.io/badge/Dataset-MVTec%20AD-green)
![Status](https://img.shields.io/badge/Preprocessing-Completed-success)

## 📑 Table of Contents

- [Overview](#-overview)
- [Dataset](#-dataset)
- [Tech Stack](#-tech-stack)
- [Preprocessing Pipeline](#️-preprocessing-pipeline)
- [Dataset Results](#-dataset-results)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Verifying the Preprocessing](#-verifying-the-preprocessing)
- [Project Status](#-project-status)

---

## 🎯 Overview

Manufacturing industries require reliable inspection systems to identify defective products and maintain product quality.

This project focuses on preparing industrial product images for automated visual quality inspection using Python and computer vision techniques.

The main objective is to build a reproducible preprocessing pipeline that:

- Combines images from multiple industrial product categories.
- Organizes images into two classes: **Good** and **Defective**.
- Analyzes dataset distribution and image properties.
- Splits the dataset into training, validation, and testing sets.
- Converts images into a consistent RGB format.
- Resizes images to a fixed resolution of 256 × 256 pixels.
- Demonstrates pixel normalization.
- Verifies the processed dataset for consistency and errors.

## 🗂 Dataset

This project uses the **MVTec Anomaly Detection (MVTec AD)** dataset.

It contains defect-free and defective industrial product images from 15 different categories.

### Product Categories

| Category | Category | Category |
|---|---|---|
| 🍾 Bottle | 🔌 Cable | 💊 Capsule |
| 🧶 Carpet | #️⃣ Grid | 🌰 Hazelnut |
| 🟫 Leather | 🔩 Metal Nut | 💊 Pill |
| 🪛 Screw | 🔲 Tile | 🪥 Toothbrush |
| 🔌 Transistor | 🪵 Wood | 🤐 Zipper |

### Dataset Organization

The original MVTec AD dataset contains:

| Folder | Contents |
|---|---|
| `train/good` | Defect-free training images |
| `test/good` | Defect-free testing images |
| `test/<defect_type>` | Images containing defects |
| `ground_truth/<defect_type>` | Pixel-level defect masks |

For this project, images are combined into two classes:

- `good/` – Defect-free product images.
- `defective/` – Product images containing defects.

### Combined Dataset Statistics

| Class | Number of Images |
|---|---:|
| Good | 4,062 |
| Defective | 1,258 |
| **Total** | **5,320** |

All 15 product categories are included in the combined dataset.

## 🛠 Tech Stack

| Purpose | Technology |
|---|---|
| Programming Language | Python 3.11 |
| Image Processing | Pillow (PIL) |
| Numerical Computing | NumPy |
| Data Analysis | Pandas |
| Visualization | Matplotlib |
| Machine Learning Utilities | Scikit-learn |
| Development Environment | Jupyter Notebook, VS Code |
| Version Control | Git & GitHub |

## ⚙️ Preprocessing Pipeline

The project is organized into three Jupyter notebooks, supported by reusable Python scripts.

### 1️⃣ Dataset Analysis

- Inspect all 15 product categories.
- Count good and defective images.
- Combine images from different categories.
- Generate dataset metadata.
- Analyze class distribution.
- Visualize category-wise image counts.
- Identify class imbalance.

### 2️⃣ Dataset Splitting

The combined dataset is divided using stratified sampling to maintain the class distribution across all splits.

| Dataset | Percentage | Images |
|---|---:|---:|
| Training | 70% | 3,724 |
| Validation | 15% | 798 |
| Testing | 15% | 798 |
| **Total** | **100%** | **5,320** |

- Random state: `42`
- Stratification based on class labels.
- Original combined dataset is preserved.
- All 15 categories are represented across the splits.

### 3️⃣ Image Preprocessing

All images are processed to ensure consistent dimensions and color representation.

| Operation | Description |
|---|---|
| Image Loading | Read images from the split directories |
| Color Conversion | Convert images to RGB |
| Image Resizing | Resize to 256 × 256 pixels |
| Interpolation | LANCZOS resampling |
| Image Format | Save processed images as PNG |
| Normalization | Demonstrate pixel scaling from 0–255 to 0–1 |

**Normalization formula:**

```python
normalized_image = image_array.astype("float32") / 255.0
```

This converts pixel values into a floating-point range between 0 and 1.

Normalization is demonstrated on a sample image using NumPy. The processed PNG files remain RGB images with `uint8` pixel values.

### 4️⃣ Dataset Verification

The processed dataset is verified to ensure:

- All images can be opened successfully.
- Every image has dimensions of 256 × 256.
- Every image is in RGB format.
- No corrupted images are present.
- Training, validation, and testing counts are maintained.

## 📊 Dataset Results

### Final Dataset Distribution

| Dataset | Good | Defective | Total |
|---|---:|---:|---:|
| Training | 2,843 | 881 | 3,724 |
| Validation | 610 | 188 | 798 |
| Testing | 609 | 189 | 798 |
| **Total** | **4,062** | **1,258** | **5,320** |

### Image Preprocessing Results

| Verification | Result |
|---|---|
| Total processed images | 5,320 |
| Image resolution | 256 × 256 |
| Color format | RGB |
| Processing errors | 0 |
| Verification errors | 0 |
| Dataset categories | 15 |

<badge color="success">All 5,320 images verified successfully</badge>

## 📁 Project Structure

```text
Quality_inspection/
│
├── dataset/
│   ├── raw/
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
│       ├── validation/
│       └── test/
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

**Note:** The `dataset/` directory and virtual environment are excluded from GitHub because of their large storage requirements. Reports, scripts, and notebooks are tracked in the repository.

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/saipuneethrokkam/Automated-Visual-Quality-Inspection.git

cd Automated-Visual-Quality-Inspection
```

### 2. Create a Virtual Environment

```bash
py -3.11 -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Download the Dataset

Download the MVTec AD dataset from its official source and extract the 15 category folders into:

```text
dataset/raw/
```

The expected structure is:

```text
dataset/raw/
├── bottle/
├── cable/
├── capsule/
├── carpet/
├── grid/
├── hazelnut/
├── leather/
├── metal_nut/
├── pill/
├── screw/
├── tile/
├── toothbrush/
├── transistor/
├── wood/
└── zipper/
```

### 5. Run the Notebooks

Open the project in VS Code and select the project's Python virtual environment as the Jupyter kernel.

Execute the notebooks in this order:

1. `01_dataset_analysis.ipynb`
2. `02_dataset_splitting.ipynb`
3. `03_image_preprocessing.ipynb`

## ✅ Verifying the Preprocessing

The processed dataset can be verified by checking its directory structure and image properties.

### 1. Check the Processed Folders

```powershell
Get-ChildItem dataset/processed/train
Get-ChildItem dataset/processed/validation
Get-ChildItem dataset/processed/test
```

### 2. Verify Image Dimensions and Color Format

```python
from pathlib import Path
from PIL import Image

processed_dir = Path("dataset/processed")

for image_path in processed_dir.rglob("*.png"):
    with Image.open(image_path) as image:
        assert image.size == (256, 256)
        assert image.mode == "RGB"

print("All processed images are valid!")
```

### 3. Check Normalized Pixel Values

```python
import numpy as np
from PIL import Image

image_path = next(
    Path("dataset/processed/train/good").iterdir()
)

image = Image.open(image_path).convert("RGB")
image_array = np.array(image)

normalized_image = image_array.astype("float32") / 255.0

print("Image shape:", normalized_image.shape)
print("Data type:", normalized_image.dtype)
print("Minimum pixel value:", normalized_image.min())
print("Maximum pixel value:", normalized_image.max())
```

Expected output:

| Check | Expected |
|---|---|
| Image shape | `(256, 256, 3)` |
| Data type | `float32` |
| Pixel range | 0.0 to 1.0 |

## 🗺 Project Status

| Stage | Status |
|---|---|
| Dataset Inspection | ✅ Completed |
| Processing of 15 Categories | ✅ Completed |
| Good and Defective Classification | ✅ Completed |
| Dataset Analysis | ✅ Completed |
| Stratified Dataset Splitting | ✅ Completed |
| Image Resizing | ✅ Completed |
| RGB Conversion | ✅ Completed |
| Normalization Demonstration | ✅ Completed |
| Dataset Verification | ✅ Completed |
| CNN-Based Defect Classification | 🔜 Future Work |
| Model Evaluation | 🔜 Future Work |

## 🎯 Conclusion

The project successfully prepares a combined industrial image dataset containing **5,320 images across 15 product categories**.

All images have been organized into good and defective classes, split into training, validation, and testing sets, resized to 256 × 256 pixels, and converted into RGB format.

The final verification confirmed that all 5,320 processed images are valid, with zero processing and verification errors.

This provides a consistent dataset foundation for future deep learning-based visual quality inspection and defect classification.

---

⭐ If you find this project useful, consider giving the repository a star!

**GitHub Repository:**  
https://github.com/saipuneethrokkam/Automated-Visual-Quality-Inspection
