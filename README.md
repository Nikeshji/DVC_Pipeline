# DVC_Pipeline

# 🚰 Water Potability Prediction using Machine Learning & DVC

## 📌 Project Overview

This project demonstrates an **end-to-end Machine Learning pipeline** for predicting water potability using the Water Potability dataset. The pipeline follows MLOps best practices by separating the workflow into multiple stages and tracking them using **DVC (Data Version Control)**.

The pipeline includes:

- Data Collection
- Data Preprocessing
- Model Training
- Model Evaluation 
- Pipeline Automation using DVC

  

┌─────────────────────────────────────────────────────────────────────────────┐
│                         DVC ML PIPELINE ARCHITECTURE                        │
└─────────────────────────────────────────────────────────────────────────────┘

     ┌─────────────────┐
     │  Raw Dataset    │
     │ water_potability│
     │    .csv         │
     └────────┬────────┘
              │
              ▼
┌─────────────────────────────┐
│  STAGE 1: DATA COLLECTION   │  → Train/Test Split (80/20)
│  src/data_collection.py     │  → Random State: 42
└─────────────┬───────────────┘
              │
     ┌────────┴────────┐
     ▼                 ▼
┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐
│x_train   │    │x_test    │    │y_train   │    │y_test    │
│.csv      │    │.csv      │    │.csv      │    │.csv      │
└────┬─────┘    └────┬─────┘    └────┬─────┘    └────┬─────┘
     │               │               │               │
     └───────────────┴───────────────┴───────────────┘
                     │
                     ▼
┌─────────────────────────────┐
│  STAGE 2: PRE-PROCESSING    │  → Missing Value Imputation (Mean)
│  src/data_prep.py           │  → Feature Integrity Check
└─────────────┬───────────────┘
              │
     ┌────────┴────────┐
     ▼                 ▼
┌──────────────┐  ┌──────────────┐
│processed/    │  │processed/    │
│x_train.csv   │  │x_test.csv    │
│y_train.csv   │  │y_test.csv    │
└──────┬───────┘  └──────┬───────┘
       │                 │
       │                 │
       ▼                 ▼
┌─────────────────────────────┐
│  STAGE 3: MODEL BUILDING    │  → Random Forest Classifier
│  src/model_building.py      │  → n_estimators=100
└─────────────┬───────────────┘              │
              │                              │
              ▼                              │
     ┌─────────────────┐                     │
     │  models/        │                     │
     │  model.pkl      │◄────────────────────┘
     └────────┬────────┘
              │
              ▼
┌─────────────────────────────┐
│  STAGE 4: MODEL EVALUATION  │  → Accuracy, Precision, Recall, F1-Score
│  src/model_evaluation.py    │  → Metrics Persistence (JSON)
└─────────────┬───────────────┘
              │
              ▼
     ┌─────────────────┐
     │  reports/       │
     │  metrics.json   │
     └─────────────────┘
🔄 Pipeline Stages


| Stage | Script                    | Description                                          | Input                                                         | Output                     |
| :---: | ------------------------- | ---------------------------------------------------- | ------------------------------------------------------------- | -------------------------- |
| **1** | `src/data_collection.py`  | Loads raw data, performs stratified train/test split | `data/raw/water_potability.csv`                               | `data/raw/*.csv` (4 files) |
| **2** | `src/data_prep.py`        | Fills missing values using column mean imputation    | `data/raw/*.csv`                                              | `data/processed/*.csv`     |
| **3** | `src/model_building.py`   | Trains Random Forest Classifier on processed data    | `data/processed/x_train.csv`, `y_train.csv`                   | `models/model.pkl`         |
| **4** | `src/model_evaluation.py` | Evaluates model on test set, computes metrics        | `data/processed/x_test.csv`, `y_test.csv`, `models/model.pkl` | `reports/metrics.json`     |
📁 Project Structure
ml_pipeline/
│
├── 📄 dvc.yaml                    # DVC pipeline definition
├── 📄 dvc.lock                    # DVC lock file (reproducibility)
├── 📄 .gitignore                  # Git ignore rules
│
├── 📂 data/
│   ├── 📂 raw/                    # Raw data (DVC tracked)
│   │   ├── water_potability.csv   # Original dataset
│   │   ├── x_train.csv
│   │   ├── x_test.csv
│   │   ├── y_train.csv
│   │   └── y_test.csv
│   │
│   └── 📂 processed/              # Processed data (DVC tracked)
│       ├── x_train.csv
│       ├── x_test.csv
│       ├── y_train.csv
│       └── y_test.csv
│
├── 📂 src/                        # Source code
│   ├── data_collection.py         # Stage 1: Data ingestion & splitting
│   ├── data_prep.py               # Stage 2: Data preprocessing
│   ├── model_building.py          # Stage 3: Model training
│   └── model_evaluation.py        # Stage 4: Model evaluation
│
├── 📂 models/                     # Trained models (DVC tracked)
│   └── model.pkl                  # Serialized Random Forest
│
├── 📂 reports/                    # Evaluation reports (DVC tracked)
│   └── metrics.json               # Model performance metrics
│
└── 📂 venv/                       # Virtual environment (Git ignored)

🎯 Usage
Run the Entire Pipeline
dvc repro

🛠️ Tech Stack
|                                               Technology                                               |      Purpose      |
| :----------------------------------------------------------------------------------------------------: | :---------------: |
|           ![Python](https://img.shields.io/badge/-Python-3776AB?logo=python\&logoColor=white)          |   Core language   |
|           ![Pandas](https://img.shields.io/badge/-Pandas-150458?logo=pandas\&logoColor=white)          | Data manipulation |
| ![Scikit-Learn](https://img.shields.io/badge/-Scikit--Learn-F7931E?logo=scikit-learn\&logoColor=white) |   ML algorithms   |
|        ![DVC](https://img.shields.io/badge/-DVC-945DD6?logo=dataversioncontrol\&logoColor=white)       |  Data versioning  |
|               ![Git](https://img.shields.io/badge/-Git-F05032?logo=git\&logoColor=white)               |  Code versioning  |


