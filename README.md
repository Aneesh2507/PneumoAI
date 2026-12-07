# PneumoAI — Improving Pneumonia Detection from Chest X-Ray Images Using Vision Transformers and Hard-Negative-Aware Learning

**PneumoAI** is an interactive Streamlit research dashboard for exploring **E5**, a hard-negative-aware Vision Transformer (`vit_base_patch16_224.augreg_in21k`) trained for binary chest X-ray classification (**Normal** vs. **Pneumonia**).

The application combines single-image inference, deterministic CLAHE preprocessing, an interactive E1–E5 experimental evaluation dashboard, confusion matrix visualizations, methodology documentation, and project limitations.

> **Safety & Clinical Disclaimer:** PneumoAI is an **academic research prototype**, not a medical diagnostic device. It has no external hospital or clinical validation. Predictions may be incorrect and must **not** be used to diagnose, rule out, or make clinical decisions about pneumonia. Always consult a qualified healthcare professional for medical interpretation.

---

## Table of Contents

- [Project Overview](#project-overview)
- [Experimental Progression (E1–E5)](#experimental-progression-e1e5)
- [Model Architecture & Inference Pipeline](#model-architecture--inference-pipeline)
- [Hard-Negative Selection Analysis](#hard-negative-selection-analysis)
- [Application Pages](#application-pages)
- [Project Structure](#project-structure)
- [Local Setup & Running the App](#local-setup--running-the-app)
- [Model Checkpoint & Deployment Notes](#model-checkpoint--deployment-notes)
- [Known Verification & Research Limitations](#known-verification--research-limitations)

---

## Project Overview

Pneumonia classification from chest X-rays often suffers from false-positive predictions on difficult **Normal** radiographs. This research project investigates whether **hard-negative-aware fine-tuning (E5)**—identifying difficult Normal training examples using an earlier model (E3) and emphasizing them during fine-tuning—reduces false positives and improves specificity while retaining high sensitivity (recall).

### Key Highlights (E5 vs. E3 on Independent Test Set)

- **E5 Accuracy:** `89.26%`
- **E5 Sensitivity (Recall):** `98.21%`
- **E5 Specificity:** `74.36%` (up from `61.11%` in E3)
- **E5 Precision:** `86.46%`
- **E5 F1-score:** `91.96%`
- **E5 ROC-AUC:** `97.25%`
- **False Positives:** Reduced from `91` (E3) to `60` (E5) on the project's independent test set

---

## Experimental Progression (E1–E5)

Five experiments compare a baseline Vision Transformer with progressively refined training strategies:

1. **E1 — Baseline ViT:** Standard two-class Vision Transformer baseline.
2. **E2 — Data Augmentation:** Introduces training data augmentation.
3. **E3 — Class-Weighted ViT:** Applies class weighting during training.
4. **E4 — ViT + SupCon:** Incorporates Supervised Contrastive Learning (`SupCon`).
5. **E5 — Hard-Negative-Aware ViT:** Fine-tunes using difficult Normal training images identified from E3 Pneumonia prediction scores.

### Recorded Independent-Test Metrics

| Experiment | Accuracy | Precision | Recall | Specificity | F1-score | ROC-AUC |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **E1 — Baseline ViT** | 78.85% | 74.81% | 99.74% | 44.02% | 85.49% | 93.54% |
| **E2 — Data Augmentation** | 81.73% | 77.60% | 99.49% | 52.14% | 87.19% | 96.39% |
| **E3 — Class-Weighted ViT** | 84.78% | 80.92% | 98.97% | 61.11% | 89.04% | 96.89% |
| **E4 — ViT + SupCon** | 84.29% | 80.29% | 99.23% | 59.40% | 88.76% | 95.75% |
| **E5 — Hard-Negative-Aware ViT** | **89.26%** | **86.46%** | 98.21% | **74.36%** | **91.96%** | **97.25%** |

### Confusion Matrices (Actual vs. Predicted)

| Experiment | True Normal (TN) | False Positive (FP) | False Negative (FN) | True Pneumonia (TP) |
| :--- | :---: | :---: | :---: | :---: |
| **E3 — Class-Weighted ViT** | 143 | 91 | 4 | 386 |
| **E4 — ViT + SupCon** | 139 | 95 | 3 | 387 |
| **E5 — Hard-Negative-Aware ViT** | 174 | 60 | 7 | 383 |

> *Note: Recorded results suggest improved specificity from E3 to E5 with a small decrease in recall; statistical significance and external clinical validation are not claimed.*

---

## Model Architecture & Inference Pipeline

### Backbone & Checkpoint Loading (`utils/model_loader.py`)
- **Architecture:** `timm.create_model("vit_base_patch16_224.augreg_in21k", pretrained=False, num_classes=2, in_chans=1)`
- **Checkpoint:** `best_vit_hard_negative.pth` (placed in the project root), loaded on CPU with `weights_only=True` and applied with `strict=True`.
- **Device selection:** Uses CUDA automatically if `torch.cuda.is_available()`, otherwise defaults to CPU.
- **Class mapping:** Index `0` → `Normal`, Index `1` → `Pneumonia`.

### Deterministic Preprocessing (`utils/preprocessing.py`)
1. Read uploaded image (`JPG`, `JPEG`, or `PNG`, max `10 MB`) in memory and convert to RGB.
2. Convert RGB image to **grayscale** (`cv2.COLOR_RGB2GRAY`).
3. Apply **CLAHE** (Contrast Limited Adaptive Histogram Equalization) with `clipLimit=2.0` and `tileGridSize=(8, 8)`.
4. Resize to **`224 × 224`** (`cv2.INTER_LINEAR`).
5. Scale pixel values to `[0, 1]` (`div(255.0)`) and normalize with mean `0.5` and standard deviation `0.5`.

### Inference (`utils/inference.py`)
- Runs under `torch.inference_mode()` on `float32` input tensor of shape `(1, 1, 224, 224)`.
- Applies `torch.softmax` to the `(1, 2)` output logits to produce class scores and selects `argmax` for the predicted label.
- Uploaded images are processed strictly in memory for the active Streamlit session and are not saved to disk.

---

## Hard-Negative Selection Analysis

Hard negatives are difficult Normal **training** images to which the E3 model assigned comparatively high Pneumonia probabilities (selection used training images, not independent test images):

- **Total Normal training images:** `1,079`
- **Selected hard negatives:** `215` (`19.93%`)
- **Minimum Pneumonia probability:** `0.3180`
- **Maximum Pneumonia probability:** `0.7117`
- **Mean Pneumonia probability among selected hard negatives:** `0.4080`

---

## Application Pages

The Streamlit multipage dashboard (`app.py`) includes:

- **Overview (`app.py`):** Project introduction, workflow progression (`Input → CLAHE → E5 ViT → Output`), headline E5 metrics, E3-to-E5 false-positive reduction summary, and E1–E5 progression bar.
- **AI Prediction (`pages/1_AI_Prediction.py`):** Single-image upload (`JPG`, `JPEG`, `PNG`, up to 10 MB), in-memory preprocessing and inference, predicted class card, and Plotly horizontal bar chart of softmax scores.
- **Model Performance (`pages/2_Model_Performance.py`):** Full E1–E5 metrics table, accuracy and specificity bar charts, multi-metric line chart, and interactive E3–E5 confusion matrix heatmaps.
- **Methodology (`pages/3_Methodology.py`):** Step-by-step experimental protocol (`01` to `09`), method component cards, and hard-negative selection statistics.
- **About Project (`pages/4_About_Project.py`):** Problem statement, aims and objectives, research contribution scope, limitations, future work, and safety notice.

---

## Project Structure

```text
Pneumonia AI/
├── app.py                        # Streamlit entry point, navigation, and Overview page
├── pages/
│   ├── 0_Overview.py             # Placeholder overview module
│   ├── 1_AI_Prediction.py        # Single X-ray upload and E5 inference UI
│   ├── 2_Model_Performance.py    # E1–E5 comparison tables, charts, and confusion matrices
│   ├── 3_Methodology.py          # Experimental pipeline and hard-negative analysis
│   └── 4_About_Project.py        # Research scope, limitations, and safety information
├── utils/
│   ├── __init__.py
│   ├── inference.py              # Softmax scoring and prediction wrapper
│   ├── model_loader.py           # ViT-Base/16 instantiation and strict checkpoint loading
│   ├── preprocessing.py          # Image validation, grayscale, CLAHE, resize, normalize
│   └── ui.py                     # Custom theme, cards, headers, and sidebar branding
├── best_vit_hard_negative.pth    # E5 trained model checkpoint (~326 MB, git-ignored)
├── requirements.txt              # Python dependencies
├── .gitignore                    # Ignores .venv, caches, images, secrets, and .pth checkpoint
└── README.md                     # Project documentation
```

---

## Local Setup & Running the App

### Prerequisites
- Python 3.10+ (a `.venv` virtual environment is configured for local use)
- The trained model weights file `best_vit_hard_negative.pth` placed in the project root directory (`Pneumonia AI/`)

### Installation (PowerShell)

If setting up a fresh virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### Run the Application

From PowerShell inside the project folder:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

By default, Streamlit serves the app locally at `http://localhost:8501`.

### Dependencies (`requirements.txt`)
- `streamlit>=1.36,<2`
- `torch>=2.2,<3`
- `torchvision>=0.17,<1`
- `timm>=1.0,<2`
- `opencv-python-headless>=4.8,<5`
- `Pillow>=10,<13`
- `numpy>=1.26,<3`
- `pandas>=2.0,<3`
- `plotly>=5.18,<7`

---

## Model Checkpoint & Deployment Notes

- The checkpoint `best_vit_hard_negative.pth` is approximately **326 MB** (341,689,361 bytes), which exceeds GitHub's standard 100 MB file size limit and is excluded in `.gitignore`.
- **Do not** commit the checkpoint directly to a standard public Git repository without Git LFS or external artifact storage.
- For cloud deployment, store `best_vit_hard_negative.pth` in a private, access-controlled object store or model registry (or release asset) and download it securely at startup using environment-configured credentials or secret URLs. Never place credentials in source code.
- Confirm your hosting provider's memory, startup-time, file-size, and storage limits before deploying (`timm` + PyTorch + ~326 MB weights).

---

## Known Verification & Research Limitations

- **Unverified workspace metadata:** Original training notebooks, class-index metadata, and dataset evaluation scripts are not present in this workspace. Consequently, the class mapping (`Normal = index 0`, `Pneumonia = index 1`) and CLAHE/normalization parameters (`clipLimit=2.0`, `tileGridSize=(8, 8)`, mean `0.5`, std `0.5`) follow the supplied project specification and are explicitly labeled in the UI as requiring independent confirmation.
- **Single public dataset:** Results are based on one public chest X-ray dataset without external hospital validation or prospective clinical testing.
- **Generalization:** Performance on unseen clinical populations, scanner types, or acquisition protocols may differ from the recorded test set metrics.
- **In-sample hard-negative mining:** Hard negatives were selected using in-sample E3 predictions on training data.
