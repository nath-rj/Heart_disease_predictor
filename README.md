# Heart Disease Prediction API

A Machine Learning-based API that predicts the possibility of heart disease using patient health information.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Logistic Regression
- Joblib
- FastAPI
- Docker
- Docker Compose

## Features

- Machine Learning model training
- Model saving using Joblib
- REST API development with FastAPI
- Heart disease prediction
- Input validation using Pydantic
- Interactive API documentation with Swagger UI
- Docker containerization

## Project Structure

```text
heart_disease_predictor/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── schemas.py
│
├── data/
│   └── heart.csv
│
├── model/
│   ├── train.py
│   └── heart_model.joblib
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .gitignore
└── README.md
```

## Dataset

Heart Disease Dataset from Kaggle.

Dataset Link: https://www.kaggle.com/datasets/johnsmith88/heart-disease-dataset

## Machine Learning Model

- Algorithm: Logistic Regression
- Problem Type: Binary Classification
- Target: Heart disease prediction (0 = No, 1 = Yes)

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Check API status |
| GET | `/info` | Model information |
| POST | `/predict` | Predict heart disease |

## Installation and Setup

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd heart_disease_predictor
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

**3. Activate the environment (Git Bash)**

```bash
source .venv/Scripts/activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Run the API**

```bash
uvicorn app.main:app --reload
```

API URL: http://localhost:8000

Swagger Documentation: http://localhost:8000/docs

## Run with Docker

**Build and start the container**

```bash
docker compose up --build
```

**Access Swagger Documentation**

http://localhost:8000/docs

**Stop the container**

```bash
docker compose down
```

## Live API

The application is deployed on Render.

**Live API URL:** https://heart-disease-predictor-h06h.onrender.com

**API Documentation (Swagger):** https://heart-disease-predictor-h06h.onrender.com/docs

## Disclaimer

This project is intended for educational purposes only and should not be used for actual medical diagnosis or treatment.