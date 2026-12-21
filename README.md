# 🔍 Automated Visual Quality Inspection System

**Building a standardized industrial image dataset for automated defect classification using Python and Computer Vision.**

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Computer Vision](https://img.shields.io/badge/Computer%20Vision-Image%20Processing-orange)
![Dataset](https://img.shields.io/badge/Dataset-MVTec%20AD-green)
![Jupyter](https://img.shields.io/badge/Development-Jupyter-orange)
![Status](https://img.shields.io/badge/Status-Preprocessing%20Completed-success)

---

## 📌 About the Project

Quality inspection is an important part of manufacturing. Identifying defective products manually can be time-consuming and inconsistent, particularly when products have different shapes, textures, and surface characteristics.

This project develops a dataset preparation workflow for an automated visual inspection system. It brings together industrial images from different product categories, organizes them based on their quality condition, and prepares them in a consistent format for subsequent machine learning applications.

The current implementation concentrates on **dataset preparation, image processing, and data verification**.

## 🎯 Project Objectives

- Build a unified dataset from multiple industrial product categories.
- Organize images into good and defective classes.
- Examine image properties and dataset distribution.
- Create separate training, validation, and testing datasets.
- Standardize image dimensions and color representation.
- Demonstrate numerical image normalization.
- Validate the final dataset before further development.

## 🗃️ Dataset Information

**Dataset:** MVTec Anomaly Detection (MVTec AD)

The dataset provides industrial images from 15 product categories, covering different materials, components, and product types.

The categories included are:

`bottle`, `cable`, `capsule`, `carpet`, `grid`, `hazelnut`, `leather`, `metal_nut`, `pill`, `screw`, `tile`, `toothbrush`, `transistor`, `wood`, and `zipper`.

### Dataset Summary

| Class | Image Count |
|---|---:|
| Good | 4,062 |
| Defective | 1,258 |
| **Total** | **5,320** |

The original category structure is reorganized into a binary classification dataset. Images belonging to different product categories are included in the same two classes.

## 🧰 Technologies Used

| Technology | Application |
|---|---|
| Python | Main programming language |
| Pillow | Image loading, conversion, and resizing |
| NumPy | Numerical image operations |
| Pandas | Dataset analysis and metadata management |
| Matplotlib | Data visualization |
| Scikit-learn | Stratified dataset splitting |
| Jupyter Notebook | Interactive development |
| VS Code | Project development environment |
| Git & GitHub | Version control and project hosting |

## 🔄 Implementation Workflow

The project follows a structured workflow, starting with the original dataset and ending with verified processed images.

### 1. Dataset Collection and Organization

The MVTec AD dataset is used as the source of industrial images.

Images are collected from the available training and testing directories. Defect-free images are assigned to the `good` class, while images containing defects are assigned to the `defective` class.

The original files are copied into a consolidated directory, preserving the source dataset.

### 2. Dataset Exploration

The combined dataset is examined to understand its structure and composition.

The analysis includes:

- Image counts for individual product categories.
- Total good and defective image counts.
- Distribution of images across categories.
- Class distribution and imbalance.
- Image dimensions and color modes.

Metadata and analysis reports are generated to maintain a record of the dataset.

### 3. Dataset Partitioning

The consolidated images are divided into three subsets using stratified sampling.

| Subset | Allocation | Number of Images |
|---|---:|---:|
| Training | 70% | 3,724 |
| Validation | 15% | 798 |
| Testing | 15% | 798 |
| **Total** | **100%** | **5,320** |

The splitting process uses a fixed random state of `42` to make the partition reproducible.

Stratification helps preserve the good and defective class proportions across the three subsets.

### 4. Image Standardization

Images from the dataset may have different dimensions and color modes. These variations are handled through a common preprocessing procedure.

The operations include:

- Loading supported image formats.
- Converting images into RGB color mode.
- Resizing images to 256 × 256 pixels.
- Saving the resulting images in PNG format.

LANCZOS resampling is used during resizing to maintain image quality.

### 5. Pixel Normalization

Pixel normalization is demonstrated using a sample processed image.

The original pixel values are represented in the range 0–255. They are converted into floating-point values between 0 and 1 using:

```python
normalized_image = image_array.astype(np.float32) / 255.0
```

This makes the image representation suitable for numerical operations commonly used in deep learning workflows.

The normalization demonstration creates a NumPy array; the processed PNG files remain RGB images with `uint8` values.

### 6. Dataset Validation

A final verification procedure checks the processed images.

The following properties are validated:

- Image readability.
- Correct image dimensions.
- RGB color representation.
- Expected image counts.
- Processing and verification errors.

This step ensures that the prepared dataset is consistent and ready for subsequent development.

## 📈 Experimental Results

The preprocessing workflow was executed across all 15 product categories.

### Dataset Partition Results

| Split | Good | Defective | Total |
|---|---:|---:|---:|
| Training | 2,843 | 881 | 3,724 |
| Validation | 610 | 188 | 798 |
| Testing | 609 | 189 | 798 |
| **Overall** | **4,062** | **1,258** | **5,320** |

### Final Image Verification

| Property | Verified Result |
|---|---|
| Total images processed | 5,320 |
| Image resolution | 256 × 256 |
| Color mode | RGB |
| Processing errors | 0 |
| Verification errors | 0 |
| Categories included | 15 |

<badge color="success">5,320 images successfully verified</badge>

## 📂 Repository Organization

```text
Automated-Visual-Quality-Inspection/
│
├── dataset/                         # Local dataset files (excluded from Git)
│   ├── raw/
│   ├── combined/
│   │   ├── good/
│   │   └── defective/
│   ├── split/
│   │   ├── train/
│   │   ├── validation/
│   │   └── test/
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

The dataset and virtual environment are excluded from version control to avoid uploading large files. The notebooks, scripts, reports, and configuration files are maintained in the repository.

## ⚙️ Installation and Execution

### Prerequisites

- Python 3.11
- Visual Studio Code
- Git
- MVTec AD dataset

### 1. Clone the Repository

```bash
git clone https://github.com/saipuneethrokkam/Automated-Visual-Quality-Inspection.git

cd Automated-Visual-Quality-Inspection
```

### 2. Create a Virtual Environment

```powershell
py -3.11 -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Required Libraries

```bash
python -m pip install -r requirements.txt
```

### 4. Prepare the Dataset

Download the MVTec AD dataset and extract its 15 product category folders into:

```text
dataset/raw/
```

### 5. Execute the Workflow

Open the project in VS Code and run the notebooks in the following order:

| Order | Notebook | Purpose |
|---|---|---|
| 01 | `01_dataset_analysis.ipynb` | Dataset exploration and analysis |
| 02 | `02_dataset_splitting.ipynb` | Training, validation, and testing partition |
| 03 | `03_image_preprocessing.ipynb` | Image conversion, resizing, and verification |

Select the `Python (Quality Inspection)` kernel when executing the notebooks.

## 🔬 Reproducibility and Verification

The project maintains metadata files for the combined dataset and each individual split.

The fixed random state ensures reproducible dataset partitioning. Image verification checks ensure that the generated processed dataset follows the required dimensions and color format.

For an additional check, the following Python code can be executed from the project root:

```python
from pathlib import Path
from PIL import Image

processed_dir = Path("dataset/processed")

total = 0
errors = 0

for path in processed_dir.rglob("*.png"):
    try:
        with Image.open(path) as img:
            if img.size != (256, 256) or img.mode != "RGB":
                errors += 1
            total += 1
    except Exception:
        errors += 1

print("Images checked:", total)
print("Verification errors:", errors)
```

## 🛣️ Future Development

The current project establishes the dataset preparation stage. Potential extensions include:

- [x] Industrial dataset organization
- [x] Binary good/defective image classification dataset
- [x] Dataset exploration and reporting
- [x] Stratified data partitioning
- [x] Image resizing and RGB conversion
- [x] Pixel normalization demonstration
- [x] Processed image verification
- [ ] Deep learning-based defect classification
- [ ] CNN architecture development
- [ ] Model training and evaluation
- [ ] Defect localization
- [ ] Model performance comparison
- [ ] Interactive visual inspection application

## 📌 Current Project Status

| Component | Status |
|---|---|
| Dataset Preparation | Completed |
| Dataset Analysis | Completed |
| Dataset Splitting | Completed |
| Image Preprocessing | Completed |
| Dataset Verification | Completed |
| Deep Learning Model | Planned |

## 🏁 Conclusion

This project establishes a structured foundation for industrial visual quality inspection by converting a multi-category image collection into a unified and standardized dataset.

A total of 5,320 images from 15 product categories have been organized into good and defective classes, partitioned into training, validation, and testing subsets, and processed into consistent 256 × 256 RGB images.

The successful verification of all processed images completes the current dataset preparation and preprocessing phase.

**The prepared dataset can serve as the starting point for future automated defect classification experiments.**

---

**Repository:** [Automated Visual Quality Inspection System](https://github.com/saipuneethrokkam/Automated-Visual-Quality-Inspection)

⭐ If you find this project interesting, feel free to explore the repository and give it a star!