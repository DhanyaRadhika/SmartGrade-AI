# 🎓 SmartGrade AI

### Student Academic Performance Analysis and Prediction System

SmartGrade AI is a machine learning-based web application designed to estimate student GPA using selected lifestyle, well-being, career-goal, and academic-support factors. It uses a Random Forest Regression model trained on an Indian higher-secondary student dataset collected in Guntur, Andhra Pradesh.

The application provides GPA estimation, student habit-based insights, and a practical action plan through an interactive Streamlit interface.

## 🚀 Live Demo

**Try SmartGrade AI here:** [Launch SmartGrade AI](https://smartgrade-ai-cms3f9ujaetstbuaa9madd.streamlit.app/)

## ✨ Features

- AI-based GPA estimation
- Random Forest Regression model
- Interactive Streamlit web application
- Six student-related input factors
- GPA comparison with the dataset average
- Student habit-based insights
- Personalized recommended action plan
- Visual GPA dashboard

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib
- Matplotlib
- Seaborn
- Jupyter Notebook

## 🤖 Machine Learning Model

**Algorithm:** Random Forest Regression

The trained model uses six selected features:

1. Time spent for sports
2. Career goal
3. Health issues
4. Impact of advisor
5. Time spent with mobile
6. Yoga or physical exercises daily

The model is saved as a serialized pipeline and loaded by the Streamlit application.

## 📊 Dataset Description

- Dataset: Indian higher-secondary student dataset
- Location: Guntur, Andhra Pradesh, India
- Collection period: 2017–2018
- Original records: 1,116
- Records after duplicate removal: 1,100
- Target variable: GPA

## 📁 Project Structure

```text
SmartGrade-AI/
│
├── app.py
├── README.md
├── requirements.txt
│
├── advanced_analysis.ipynb
│
├── data/
│   └── Data.xlsx
│
└── models/
    ├── smartgrade_indian_rf.pkl
    └── model_info.json
```

## ⚙️ Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/DhanyaRadhika/SmartGrade-AI.git
```

### 2. Navigate to the project directory

```bash
cd SmartGrade-AI
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📈 Model Evaluation

The Random Forest model was evaluated using repeated cross-validation and a separate test set.

- Test MAE: 0.6224
- Test RMSE: 0.7893
- Test R²: 0.0636

The model demonstrates limited predictive performance. Its estimates should be interpreted cautiously.

## ⚠️ Limitations and Disclaimer

- This is an experimental educational machine learning project.
- The dataset was collected in 2017–2018 from a specific geographical region.
- The model has limited predictive performance and may not generalize to other student populations.
- The displayed GPA is an estimate, not an actual academic result.
- The application must not be used for admissions, grading, placement, or other high-stakes decisions.
- Habit-based suggestions are general guidance and do not establish causal relationships with GPA.

## 👩‍💻 Developed As

A Machine Learning project focused on student academic performance analysis and GPA estimation.

**Project:** SmartGrade AI
