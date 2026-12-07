
## 🚀 Live Demo

[Click here to view the Campus Placement & Career Analytics Dashboard](https://campus-placement-analytics1-ifpar5tjvanl9rqvnmumsb.streamlit.app/)

# Campus Placement & Career Analytics System

An interactive, machine-learning-based dashboard designed to analyze campus placement data, explore student career trends, and predict placement outcomes.

## Project Overview

The Campus Placement & Career Analytics System combines Python, Machine Learning, SQLite, and Streamlit to provide an interactive platform for understanding placement statistics and student career outcomes.

## Features

- Interactive placement analytics dashboard
- Student placement statistics
- Salary distribution analysis
- Data visualization and charts
- Student data exploration and filtering
- Machine learning-based placement prediction
- SQLite database integration

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- SQLite
- Matplotlib / Plotly

## Project Structure

```text
Campus-Placement-Analytics1/
│
├── data/
│   └── placement.csv
│
├── database/
│   ├── create_database.py
│   └── placement.db
│
├── model/
│   ├── placement_model.pkl
│   ├── scaler.pkl
│   └── train_model.py
│
├── analysis.py
├── app.py
├── generate_data.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/SUPRIYA-VENKATESAN/Campus-Placement-Analytics1.git
```

### 2. Navigate to the project folder

```bash
cd Campus-Placement-Analytics1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

## Machine Learning

The project uses a trained machine learning model to support placement outcome predictions.

The trained model and feature scaler are stored in the `model/` directory.

## Database

SQLite is used to store and manage placement-related data.

## Author

**Supriya V**

Artificial Intelligence and Data Science

Sri Sairam Engineering College
