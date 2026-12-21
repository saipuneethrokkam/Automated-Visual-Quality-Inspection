# Automated Visual Quality Inspection System

## 1. Project Overview

This project focuses on preparing an industrial image dataset for an Automated Visual Quality Inspection System using Python and Computer Vision techniques.

The objective is to organize product images into Good and Defective classes, analyze the dataset, perform stratified splitting, and preprocess images for subsequent defect-detection tasks.

## 2. Dataset

**Dataset:** MVTec Anomaly Detection (MVTec AD)

**Product Categories:** 15

- Bottle
- Cable
- Capsule
- Carpet
- Grid
- Hazelnut
- Leather
- Metal Nut
- Pill
- Screw
- Tile
- Toothbrush
- Transistor
- Wood
- Zipper

**Total Images:** 5,320

| Class | Images |
|---|---:|
| Good | 4,062 |
| Defective | 1,258 |
| **Total** | **5,320** |

## 3. Dataset Organization

Images from all 15 product categories were combined into two classes:

- `good` – Images without visible defects.
- `defective` – Images containing product defects.

The original dataset was preserved, and image copies were used for dataset organization.

## 4. Dataset Splitting

The combined dataset was divided using stratified sampling.

| Dataset | Images | Percentage |
|---|---:|---:|
| Training | 3,724 | 70% |
| Validation | 798 | 15% |
| Testing | 798 | 15% |
| **Total** | **5,320** | **100%** |

Random state: 42

## 5. Image Preprocessing

The following preprocessing operations were performed:

1. Image loading and validation.
2. Conversion of images into RGB format.
3. Resizing images to 256 × 256 pixels.
4. Pixel normalization demonstration using division by 255.
5. Verification of image dimensions and color modes.

**Preprocessing Results:**

- Total images processed: 5,320
- Processing errors: 0
- Image dimensions: 256 × 256
- Color format: RGB

Normalization was demonstrated on a sample image using NumPy. The processed PNG files remain RGB images with uint8 pixel values.

## 6. Project Structure

```text
Quality_inspection/
│
├── dataset/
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
│
├── reports/
│
├── README.md
└── requirements.txt
```

## 7. Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Pillow (PIL)
- Scikit-learn
- Jupyter Notebook
- VS Code

## 8. Conclusion

Dataset analysis, combination, splitting, and image preprocessing were completed successfully.

A total of 5,320 images from 15 product categories were organized into Good and Defective classes. The images were split into training, validation and testing subsets and resized to a consistent resolution of 256 × 256 pixels.

The prepared dataset provides a foundation for subsequent automated visual defect-detection work.

**Project Status:** Dataset Preparation and Image Preprocessing Completed.