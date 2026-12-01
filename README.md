# HealthTrack AI 🩺

### AI-Powered Symptom Analysis and Health Suggestion System

HealthTrack AI is a machine learning-based web application that analyses user-selected symptoms and provides the top three possible condition suggestions with model scores.

This project demonstrates how machine learning can be integrated into a Streamlit application with user authentication, prediction history and data management.

## Features

- User registration and login
- Secure password hashing
- Interactive symptom checker
- Machine learning-based condition suggestions
- Top 3 predictions with model scores
- Prediction history stored using SQLite
- Prediction history export as CSV
- Clear prediction history
- User profile and logout functionality

## Machine Learning

- Algorithm: Random Forest Classifier
- Library: Scikit-learn
- Dataset: Synthetic symptom dataset
- Input: 12 binary symptom features
- Output: Top 3 condition suggestions
- Model storage: Joblib / Pickle model bundle

### Conditions covered

1. Common Cold-like
2. Flu-like
3. Allergy-like
4. Migraine-like
5. Gastrointestinal-like
6. Fatigue-like

**Note:** The model scores are experimental scores generated from a small synthetic dataset. They are not clinically validated probabilities.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| Model Storage | Joblib |
| Database | SQLite |
| Password Security | PBKDF2-HMAC SHA-256 |
| Version Control | Git and GitHub |

## Project Structure

```text
HealthTrack-AI/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── assets/
│
├── data/
│   └── symptom_dataset.csv
│
├── models/
│   └── symptom_model.pkl
│
├── pages/
│   ├── Dashboard.py
│   ├── History.py
│   ├── My_Profile.py
│   └── Symptom_Checker.py
│
├── src/
│   ├── database.py
│   ├── explore_data.py
│   ├── predict.py
│   ├── preprocessing.py
│   └── train_model.py
│
└── tests/
    └── test_app.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Ashok892002/HealthTrack-AI.git
cd HealthTrack-AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser at:

`http://localhost:8501`

## Running the Tests

```bash
python -m pytest tests/ -v
```

## AI Usage Disclosure

AI assistance was used during development for guidance with application structure, code implementation, debugging, documentation and troubleshooting.

The generated code and suggestions were reviewed, tested and adapted as part of the project development process.

## Important Medical Disclaimer

HealthTrack AI is an educational demonstration project developed using synthetic data.

It is not a medical diagnostic tool and must not be used for actual medical decisions, treatment recommendations or emergency situations.

Users should consult qualified healthcare professionals for medical advice.

## Developer

**Ashok Kumar S**

GitHub: https://github.com/Ashok892002

Project Repository: https://github.com/Ashok892002/HealthTrack-AI

---

**HealthTrack AI | Machine Learning Project | 2026**