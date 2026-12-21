# 🔍 Automated Visual Quality Inspection System

A computer vision project focused on preparing industrial component images for automated identification of defective and non-defective products.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Computer Vision](https://img.shields.io/badge/Computer%20Vision-Image%20Processing-orange)
![CNN](https://img.shields.io/badge/Deep%20Learning-CNN-green)
![Jupyter](https://img.shields.io/badge/Development-Jupyter-orange)
![Status](https://img.shields.io/badge/Preprocessing-Completed-success)

## 📑 Table of Contents

- [Project Overview](#-project-overview)
- [Problem Statement](#-problem-statement)
- [Dataset Description](#-dataset-description)
- [Technology Stack](#️-technology-stack)
- [Preprocessing Workflow](#-preprocessing-workflow)
- [Dataset Results](#-dataset-results)
- [Project Structure](#-project-structure)
- [Installation and Execution](#-installation-and-execution)
- [Verification](#-verification)
- [Future Scope](#-future-scope)
- [Project Status](#-project-status)

## 🎯 Project Overview

In manufacturing environments, product quality inspection plays an important role in identifying damaged or defective components before they reach customers.

Manual inspection can be time-consuming and may produce inconsistent results. This project aims to establish the data preparation foundation for an automated visual inspection system using computer vision and deep learning.

Images collected from different industrial component categories are combined into a unified dataset containing two classes:

- **Good:** Images of non-defective components.
- **Defective:** Images of components containing visible defects.

The current phase focuses on dataset organization, image preprocessing, visualization, and verification.

## ⚠️ Problem Statement

Industrial components can have different shapes, textures, surfaces, and defect characteristics.

A visual inspection system must be able to work with images from multiple component categories while maintaining consistent input dimensions and image formats.

The objective is to prepare a combined image dataset that can be used as input for a future CNN-based defect classification system.

## 🗂 Dataset Description

The dataset contains industrial component images collected from multiple product categories.

Instead of maintaining separate datasets for individual components, the images are consolidated into a common binary classification structure.

### Dataset Classes

| Class | Description |
|---|---|
| Good | Non-defective industrial component images |
| Defective | Industrial component images containing defects |

### Dataset Organization

```text
dataset/
│
├── good/
│   ├── image_001
│   ├── image_002
│   └── ...
│
└── defective/
    ├── image_001
    ├── image_002
    └── ...
```

### Dataset Characteristics

- Multiple industrial component categories.
- Both defective and non-defective samples.
- Combined binary classification structure.
- Category-wise image inspection.
- Separate training, validation, and testing datasets.

## 🛠️ Technology Stack

| Purpose | Technology |
|---|---|
| Programming Language | Python |
| Image Processing | Pillow, OpenCV |
| Numerical Operations | NumPy |
| Dataset Management | Pandas |
| Visualization | Matplotlib |
| Data Splitting | Scikit-learn |
| Development | Jupyter Notebook, VS Code |
| Version Control | Git, GitHub |

## ⚙️ Preprocessing Workflow

The preprocessing workflow is designed to transform the collected industrial images into a consistent dataset.

### 1️⃣ Dataset Inspection

- Examine the available component categories.
- Identify good and defective image folders.
- Count images category-wise.
- Inspect the dataset directory structure.
- Identify unreadable or invalid images.

### 2️⃣ Dataset Combination

Images from individual component categories are consolidated into two main classes.

- Collect non-defective images into `good`.
- Collect defective images into `defective`.
- Maintain unique filenames to avoid overwriting.
- Preserve the original dataset.
- Maintain image metadata for tracking.

### 3️⃣ Category-wise Visualization

Visual inspection is performed to understand the differences between normal and defective component images.

- Display good and defective samples.
- Examine images from individual categories.
- Visually identify defect characteristics.
- Compare normal and defective surface conditions.

### 4️⃣ Dataset Splitting

The combined dataset is organized into three subsets.

| Dataset | Percentage | Images |
|---|---:|---:|
| Training | 70% | 3,724 |
| Validation | 15% | 798 |
| Testing | 15% | 798 |
| **Total** | **100%** | **5,320** |

Stratified sampling is used to maintain the class distribution across the subsets.

### 5️⃣ Image Preprocessing

Images are standardized to maintain consistency before future model development.

| Operation | Configuration |
|---|---|
| Image Loading | Supported image formats |
| Color Conversion | RGB |
| Image Resizing | 256 × 256 pixels |
| Image Output | PNG |
| Resampling | LANCZOS |

### 6️⃣ Dataset Verification

The final dataset undergoes verification to ensure that preprocessing has been completed correctly.

- Check image readability.
- Verify image dimensions.
- Validate RGB color mode.
- Check the number of images in each class.
- Identify invalid or incorrectly processed images.

## 📊 Dataset Results

### Overall Dataset Distribution

| Class | Number of Images |
|---|---:|
| Good | 4,062 |
| Defective | 1,258 |
| **Total** | **5,320** |

### Training, Validation and Testing Distribution

| Dataset | Good | Defective | Total |
|---|---:|---:|---:|
| Training | 2,843 | 881 | 3,724 |
| Validation | 610 | 188 | 798 |
| Testing | 609 | 189 | 798 |
| **Total** | **4,062** | **1,258** | **5,320** |

### Preprocessing Verification

| Verification | Result |
|---|---|
| Total images | 5,320 |
| Image resolution | 256 × 256 |
| Color mode | RGB |
| Processing errors | 0 |
| Verification errors | 0 |

<badge color="success">All processed images successfully verified</badge>

## 📁 Project Structure

```text
Automated-Visual-Quality-Inspection/
│
├── dataset/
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
├── requirements.txt
├── .gitignore
└── README.md
```

Large dataset files and the virtual environment are excluded from GitHub. The source code, notebooks, reports, and documentation are maintained in the repository.

## 🚀 Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/saipuneethrokkam/Automated-Visual-Quality-Inspection.git

cd Automated-Visual-Quality-Inspection
```

### 2. Create a Virtual Environment

```powershell
py -3.11 -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Prepare the Dataset

Obtain the combined industrial components dataset and place the original images in the expected project directory structure.

The dataset itself is not included in this GitHub repository.

### 5. Execute the Notebooks

Open the repository in VS Code and execute the available notebooks in sequence:

1. Dataset analysis
2. Dataset splitting
3. Image preprocessing

Select the appropriate Python environment as the Jupyter kernel.

## ✅ Verification

The processed images can be checked using Python.

```python
from pathlib import Path
from PIL import Image

processed_dir = Path("dataset/processed")

total_images = 0
errors = 0

for image_path in processed_dir.rglob("*.png"):
    try:
        with Image.open(image_path) as image:
            if image.size != (256, 256):
                errors += 1

            if image.mode != "RGB":
                errors += 1

            total_images += 1

    except Exception:
        errors += 1

print("Total images:", total_images)
print("Verification errors:", errors)
```

Expected verification:

| Property | Expected |
|---|---|
| Image dimensions | 256 × 256 |
| Color representation | RGB |
| Verification errors | 0 |

## 🛣️ Future Scope

The current implementation establishes the dataset preparation stage. Further development can extend the project into a complete automated inspection system.

- [x] Dataset inspection
- [x] Category-wise image analysis
- [x] Good and defective image organization
- [x] Combined dataset creation
- [x] Dataset splitting
- [x] Image resizing
- [x] RGB conversion
- [x] Image verification
- [ ] CNN-based defect classification
- [ ] Model training and validation
- [ ] Model performance evaluation
- [ ] Defect detection improvements
- [ ] Deployment of an inspection application

## 📌 Project Status

| Development Stage | Status |
|---|---|
| Dataset Collection | Completed |
| Dataset Combination | Completed |
| Dataset Analysis | Completed |
| Dataset Splitting | Completed |
| Image Preprocessing | Completed |
| Dataset Verification | Completed |
| CNN Model Development | Planned |
| Model Evaluation | Planned |

## 🏁 Conclusion

The project establishes a unified dataset preparation workflow for industrial visual quality inspection.

By combining images from multiple component categories into good and defective classes, the dataset provides a common foundation for future automated defect classification.

The completed preprocessing workflow standardizes the images, organizes the dataset into training, validation, and testing subsets, and verifies the final image collection.

**The next development phase will focus on building a CNN-based system to distinguish defective components from non-defective components.**

---

⭐ Thank you for visiting this project!

**Repository:** [Automated Visual Quality Inspection System](https://github.com/saipuneethrokkam/Automated-Visual-Quality-Inspection)
