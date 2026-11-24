# 🎓 Student Marks Prediction System

A Python and Machine Learning project that predicts a student's expected exam score using academic and lifestyle-related factors. 📊 The system also calculates grades and provides personalized study recommendations. 📚

## 📌 Project Overview

The system uses **Linear Regression** to estimate a student's exam score based on six important factors:

- 📖 Weekly study hours
- 🏫 Attendance percentage
- 😴 Daily sleep hours
- 📝 Previous exam score
- 👨‍🏫 Tutoring sessions
- 🏃 Weekly physical activity

It generates a student report containing the predicted score, grade, and study recommendations. 🎯

## ✨ Features

- 📂 Loads student performance data from a CSV file.
- 🔀 Splits the dataset into training and testing sets.
- 🤖 Trains a Linear Regression model.
- 📈 Evaluates model performance using MAE and R² score.
- 💾 Saves the trained model as `marks_model.pkl`.
- 🔮 Predicts student exam marks through an interactive terminal.
- 🏆 Calculates grades from A+ to F.
- 💡 Provides personalized study recommendations.
- ✅ Validates user inputs.

## 🛠️ Technology Stack

- 🐍 **Python**
- 🐼 **Pandas** – Data handling and analysis
- 🤖 **Scikit-learn** – Machine Learning model
- 💾 **Joblib** – Model saving and loading
- 📊 **CSV Dataset** – Student performance data

## 📁 Project Structure

```text
StudentMarksPredectionSystem/
│
├── 📄 StudentPerformanceFactors.csv
├── 🐍 train_model.py
├── 💾 marks_model.pkl
└── 📘 README.md
```

## 🚀 Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/ADI-1681/StudentMarksPredectionSystem.git
```

```bash
cd StudentMarksPredectionSystem
```

### 2️⃣ Install Dependencies

```bash
py -m pip install pandas scikit-learn joblib
```

### 3️⃣ Run the Project

```bash
py train_model.py
```

🎉 The program loads the dataset, trains and evaluates the model, saves the trained model, and starts the interactive prediction system.

## ⚙️ How It Works

1. 📂 **Dataset Loading** – Loads the CSV dataset using Pandas.
2. 🎯 **Feature Selection** – Selects six factors for predicting exam scores.
3. 🔀 **Data Splitting** – Splits the dataset into 80% training and 20% testing data.
4. 🤖 **Model Training** – Trains a Linear Regression model.
5. 📊 **Model Evaluation** – Calculates Mean Absolute Error (MAE) and R² score.
6. 💾 **Model Saving** – Saves the trained model using Joblib.
7. 🔮 **Prediction** – Accepts student details and predicts exam marks.
8. 📋 **Student Report** – Generates predicted marks, grades, and recommendations.

## 🏆 Grade Criteria

| 📊 Predicted Score | 🎓 Grade |
|---|---|
| 90 and above | A+ 🥇 |
| 80–89.99 | A 🥈 |
| 70–79.99 | B 🥉 |
| 60–69.99 | C |
| 50–59.99 | D |
| Below 50 | F ❌ |

## 📝 Input Parameters

| Parameter | Accepted Range |
|---|---|
| 📖 Weekly Study Hours | 1–44 |
| 🏫 Attendance | 60–100% |
| 😴 Daily Sleep Hours | 4–10 |
| 📊 Previous Exam Score | 50–100 |
| 👨‍🏫 Tutoring Sessions | 0–8 |
| 🏃 Weekly Physical Activity | 0–6 hours |

## 💻 Example Input

```text
Study hours per week: 20
Attendance percentage: 85
Daily sleep hours: 8
Previous exam score: 70
Tutoring sessions: 3
Physical activity hours per week: 4
```

### 📋 Generated Student Report

The system displays:

- 🔮 Predicted Exam Score
- 🎓 Grade
- 📚 Study Recommendations
- 📊 Student Performance Summary

## 🔮 Future Improvements

- 🌐 Develop a Flask-based web interface.
- 📊 Add interactive charts and data visualizations.
- 🤖 Compare multiple Machine Learning algorithms.
- 🧠 Improve study recommendations.
- 🧪 Add automated model testing.

## ⚠️ Limitations

- 📂 Predictions depend on the quality of the dataset.
- 📊 MAE and R² scores are calculated during execution.
- 💡 Study recommendations are based on predefined rules.
- 🔮 Predicted marks are estimates, not guaranteed results.

## 👨‍💻 Author

**Adi (ADI-1681)**

🔗 GitHub: [ADI-1681](https://github.com/ADI-1681)

---

⭐ If you find this project interesting, consider giving it a star!
