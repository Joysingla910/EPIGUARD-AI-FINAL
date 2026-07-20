# AI Engine — EPIGUARD AI

The AI Engine powers the ECG arrhythmia detection module of EPIGUARD AI.

It contains the complete machine learning pipeline used for training, evaluating and deploying the ECG classification model used by the FastAPI backend.

---

# Overview

The model is trained using the MIT-BIH Arrhythmia Dataset.

Each ECG heartbeat is represented using **187 ECG signal samples**, which are used as input features for the machine learning model.

The trained model is exported and loaded by the FastAPI backend to perform ECG beat classification on uploaded ECG CSV files.

---

# Directory Structure

```text
ai-engine/
│
├── datasets/
│   ├── mitbih_train.csv
│   └── mitbih_test.csv
│
├── models/
│   └── best_model.pkl
│
├── plots/
│
├── results/
│
├── train_model_v2.py
│
└── README.md
```

---

# Machine Learning Pipeline

```text
MIT-BIH Dataset
        │
        ▼
Data Cleaning
        │
        ▼
Feature Selection
(187 ECG Samples)
        │
        ▼
Train/Test Split
        │
        ▼
XGBoost Classifier
        │
        ▼
Model Evaluation
        │
        ▼
best_model.pkl
        │
        ▼
FastAPI Backend
```

---

# Dataset

The model is trained using the MIT-BIH Arrhythmia Dataset.

Dataset characteristics:

- ECG heartbeat classification
- 187 ECG signal values per heartbeat
- Multi-class classification
- Five ECG beat categories

The final column in the dataset represents the target class and is removed before inference.

---

# ECG Beat Classes

| Class | Description |
|------:|-------------|
| 0 | Normal Beat |
| 1 | Supraventricular Beat |
| 2 | Ventricular Beat |
| 3 | Fusion Beat |
| 4 | Unknown Beat |

---

# Model

Current model:

- XGBoost Classifier

The trained model is stored as:

```text
models/best_model.pkl
```

The backend automatically loads this model during startup.

---

# Training

Install dependencies:

```bash
pip install -r requirements.txt
```

Train the model:

```bash
python train_model_v2.py
```

The training script performs:

- Dataset loading
- Data preprocessing
- Model training
- Model evaluation
- Model serialization

---

# Prediction Workflow

```text
ECG CSV
      │
      ▼
FastAPI Backend
      │
      ▼
Data Validation
      │
      ▼
187 ECG Samples
      │
      ▼
XGBoost Model
      │
      ▼
Beat Prediction
      │
      ▼
Prediction Confidence
      │
      ▼
ECG Summary
```

---

# Backend Integration

The FastAPI backend loads the trained model from:

```text
ai-engine/models/best_model.pkl
```

The ECG prediction endpoint returns:

- Beat predictions
- Confidence scores
- Total samples
- Normal beats
- Abnormal beats
- Overall ECG status
- Risk level

---

# Technologies Used

- Python
- XGBoost
- Scikit-learn
- Pandas
- NumPy
- Joblib

---

# Future Improvements

Planned improvements include:

- Hyperparameter optimization
- SHAP-based explainability
- Cross-validation
- Model versioning
- Live ECG streaming support
- Signal preprocessing pipeline
- Real-time heartbeat segmentation

---

# Academic Disclaimer

This machine learning model is developed for academic, educational and engineering purposes.

It is intended to demonstrate the deployment of an ECG classification pipeline and should not be considered a clinically validated diagnostic system.
