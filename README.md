# HealthTrack AI 🩺

### AI-Powered Symptom Analysis and Health Suggestion System

HealthTrack AI is a machine learning-based web application that analyses user-selected symptoms and provides the top three possible condition suggestions with model scores.

The project demonstrates the integration of machine learning, Streamlit, user authentication and SQLite-based prediction history in a web application.

**Live Demo:** https://healthtrack-ai-ashok.streamlit.app/

**GitHub Repository:** https://github.com/Ashok892002/HealthTrack-AI

## Features

- User registration and login
- Password hashing using PBKDF2-HMAC SHA-256
- Interactive symptom checker
- Input validation for empty symptom selection
- Machine learning-based condition suggestions
- Top 3 predictions with model scores
- Prediction history stored using SQLite
- Export prediction history as CSV
- Clear prediction history
- User profile and logout functionality
- Error handling for prediction failures

## Machine Learning

### Dataset

The application uses a small synthetic symptom dataset created for demonstration and development purposes.

- Total records: 30
- Input features: 12 binary symptom features
- Target: Condition category
- Number of classes: 6

### Symptoms Used

1. Fever
2. Cough
3. Sore throat
4. Runny nose
5. Sneezing
6. Headache
7. Fatigue
8. Body aches
9. Nausea
10. Diarrhea
11. Itchy eyes
12. Light sensitivity

Each symptom is represented as a binary value:
- `1` – Symptom selected
- `0` – Symptom not selected

### Conditions Covered

1. Common Cold-like
2. Flu-like
3. Allergy-like
4. Migraine-like
5. Gastrointestinal-like
6. Fatigue-like

### Model Training Process

- Algorithm: Random Forest Classifier
- Library: Scikit-learn
- Number of estimators: 200
- Random state: 42
- Class weighting: Balanced
- Evaluation: Stratified 5-fold cross-validation

The training pipeline validates the dataset, separates symptom features from the target column, evaluates the model using cross-validation, and trains the final model using the complete dataset.

Evaluation includes:
- Accuracy score
- Classification report
- Confusion matrix

The trained model, feature names and class information are saved together using Joblib.

**Important:** The dataset is very small and synthetic. Evaluation results and model scores are for software-development demonstration only. They do not represent clinically validated accuracy or medical probabilities.

## Example Input and Output

**Selected symptoms:**
- Headache
- Body aches
- Light sensitivity

**Example model output:**

| Possible condition | Model score |
|---|---:|
| Migraine-like | 68.00% |
| Flu-like | 24.50% |
| Fatigue-like | 4.00% |

These are example scores observed during testing. Results may vary depending on the selected symptoms.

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
| Testing | Pytest |
| Version Control | Git and GitHub |
| Deployment | Streamlit Community Cloud |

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

## Model Training

To retrain the model using the synthetic dataset:

```bash
python src/train_model.py
```

This command performs dataset validation, 5-fold cross-validation, final model training and model saving.

## Running the Tests

```bash
python -m pytest tests/ -v
```

The project includes automated tests for password hashing, user registration, duplicate registration, authentication and prediction history management.

## Key Technical Decisions

- **Random Forest:** Selected as a straightforward classification algorithm for the demonstration dataset.
- **Binary symptom encoding:** Represents each symptom consistently as selected or not selected.
- **Stratified cross-validation:** Helps evaluate model performance while maintaining class proportions across folds.
- **SQLite:** Provides lightweight local storage for user accounts and prediction history.
- **Joblib:** Saves the trained model and associated feature information for reuse.
- **Streamlit:** Enables a multi-page interactive web application using Python.

## Testing and Verification

The following checks were performed during development:

- Model training and prediction execution
- Dataset validation
- Top-three prediction output
- User registration and login
- Prediction history saving and retrieval
- CSV export functionality
- Automated tests using Pytest
- Dependency verification using `pip check`
- Live application testing after deployment

## AI Usage Disclosure

ChatGPT was used as an AI assistance tool during development for:

- Application architecture and implementation guidance
- Python and machine learning code assistance
- Debugging and troubleshooting
- Documentation and README preparation
- Testing guidance and code explanations

The suggestions were reviewed and adapted during development. Application functionality, model predictions, database operations, automated tests and deployment were checked by running the project and testing the live application.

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