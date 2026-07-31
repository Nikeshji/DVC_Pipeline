# DVC_Pipeline

# 🚰 Water Potability Prediction using Machine Learning & DVC

## 📌 Project Overview

This project demonstrates an **end-to-end Machine Learning pipeline** for predicting water potability using the Water Potability dataset. The pipeline follows MLOps best practices by separating the workflow into multiple stages and tracking them using **DVC (Data Version Control)**.

The pipeline includes:

- Data Collection
- Data Preprocessing
- Model Training
- Model Serialization
- Pipeline Automation using DVC

---

# 📂 Project Structure

```
ml_pipeline/
│
├── data/
│   ├── raw/
│   │   ├── water_potability.csv
│   │   ├── x_train.csv
│   │   ├── x_test.csv
│   │   ├── y_train.csv
│   │   └── y_test.csv
│   │
│   └── processed/
│       ├── x_train.csv
│       ├── x_test.csv
│       ├── y_train.csv
│       └── y_test.csv
│
├── models/
│   └── model.pkl
│
├── src/
│   ├── data_collection.py
│   ├── data_prep.py
│   └── model_building.py
│
├── dvc.yaml
├── dvc.lock
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 📊 Dataset

Dataset: Water Potability Dataset

Target Variable:

- Potability (0 = Not Drinkable, 1 = Drinkable)

Features include:

- pH
- Hardness
- Solids
- Chloramines
- Sulfate
- Conductivity
- Organic Carbon
- Trihalomethanes
- Turbidity

---

# ⚙️ Technologies Used

- Python 3.12
- Pandas
- NumPy
- Scikit-Learn
- DVC
- Pickle
- Git & GitHub

---

# 🚀 Pipeline Workflow

## Stage 1 – Data Collection

The script:

```
src/data_collection.py
```

performs:

- Load dataset
- Split dataset into training and testing sets
- Save train and test data into the raw directory

Output

```
raw/data/
```

---

## Stage 2 – Data Preprocessing

The script

```
src/data_prep.py
```

performs:

- Load raw datasets
- Handle missing values
- Save processed datasets

Output

```
data/processed/
```

---

## Stage 3 – Model Building

The script

```
src/model_building.py
```

performs:

- Load processed data
- Train Random Forest Classifier
- Save trained model

Output

```
models/model.pkl
```

---

# 🔄 DVC Pipeline

The entire workflow is managed by DVC.

Run the complete pipeline

```bash
dvc repro
```

Force pipeline execution

```bash
dvc repro --force
```

Visualize pipeline

```bash
dvc dag
```

---

# 💻 Installation

Clone Repository

```bash
git clone https://github.com/your_username/ml_pipeline.git
```

Move inside project

```bash
cd ml_pipeline
```

Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run Project

Execute complete pipeline

```bash
dvc repro
```

---

# 📈 Model

Algorithm Used

- Random Forest Classifier

Evaluation Metric

- Accuracy Score

Model Location

```
models/model.pkl
```

---

# 📦 Requirements

```
pandas
numpy
scikit-learn
dvc
```

Install

```bash
pip install -r requirements.txt
```

---

# 📌 Future Improvements

- Feature Engineering
- Hyperparameter Tuning
- MLflow Integration
- Docker Support
- FastAPI Deployment
- GitHub Actions CI/CD
- Model Monitoring
- Unit Testing

---

# 👨‍💻 Author

Nikesh Singh

Machine Learning | MLOps | GenAI Engineer

GitHub:
https://github.com/Nikeshji

LinkedIn:
https://www.linkedin.com/in/your-linkedin-profile/

---

# ⭐ If you found this project useful, don't forget to Star the repository.
