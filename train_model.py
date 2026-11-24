
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score


print("\n==========================================")
print(" STUDENT ACADEMIC PERFORMANCE SYSTEM")
print("==========================================")

# STEP 1: Load dataset

print("\nSTEP 1: LOADING DATASET")

df = pd.read_csv("StudentPerformanceFactors.csv")

print("Dataset loaded successfully!")
print("Total records:", len(df))
print("Total columns:", len(df.columns))

# STEP 2: Select features

features = [
    "Hours_Studied",
    "Attendance",
    "Sleep_Hours",
    "Previous_Scores",
    "Tutoring_Sessions",
    "Physical_Activity"
]

X = df[features]
y = df["Exam_Score"]

print("\nSTEP 2: SELECTING FEATURES")

for feature in features:
    print("-", feature)

print("Target: Exam_Score")

# STEP 3: Split dataset

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42
)

print("\nSTEP 3: DATASET SPLITTING")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# STEP 4: Train model

print("\nSTEP 4: TRAINING MODEL")

model = LinearRegression()
model.fit(X_train, y_train)

print("Model trained successfully!")

# STEP 5: Evaluate model

print("\nSTEP 5: MODEL EVALUATION")

predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("Mean Absolute Error:", round(mae, 2))
print("R2 Score:", round(r2, 3))

# STEP 6: Save model

joblib.dump(model, "marks_model.pkl")

print("\nSTEP 6: MODEL SAVED")
print("File: marks_model.pkl")


# STEP 7: Grade calculator

def calculate_grade(marks):

    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


# STEP 8: Study recommendations

def recommendation(marks, attendance, hours):

    suggestions = []

    if marks >= 80:
        suggestions.append(
            "Excellent performance! Maintain your routine."
        )
    else:
        suggestions.append(
            "Revise your subjects regularly."
        )

    if attendance < 75:
        suggestions.append(
            "Improve your class attendance."
        )

    if hours < 10:
        suggestions.append(
            "Try to increase your weekly study hours."
        )

    if marks < 60:
        suggestions.append(
            "Focus on basic concepts and practice questions."
        )

    if marks >= 60 and attendance >= 75 and hours >= 10:
        suggestions.append(
            "Continue your current study habits."
        )

    return suggestions


# STEP 9: Interactive prediction

print("\n==========================================")
print("       STUDENT MARKS PREDICTION")
print("==========================================")

while True:

    print("\nEnter student details")
    print("Type 'exit' to close the program.")

    try:

        hours = input("\nStudy hours per week: ")

        if hours.lower() == "exit":
            break

        hours = float(hours)

        attendance = float(
            input("Attendance percentage: ")
        )

        sleep = float(
            input("Daily sleep hours: ")
        )

        previous = float(
            input("Previous exam score: ")
        )

        tutoring = int(
            input("Tutoring sessions: ")
        )

        activity = float(
            input("Physical activity hours per week: ")
        )

        # Validate inputs according to dataset

        if not 1 <= hours <= 44:
            print("Study hours must be between 1 and 44.")
            continue

        if not 60 <= attendance <= 100:
            print("Attendance must be between 60 and 100.")
            continue

        if not 4 <= sleep <= 10:
            print("Sleep hours must be between 4 and 10.")
            continue

        if not 50 <= previous <= 100:
            print("Previous score must be between 50 and 100.")
            continue

        if not 0 <= tutoring <= 8:
            print("Tutoring sessions must be between 0 and 8.")
            continue

        if not 0 <= activity <= 6:
            print("Physical activity must be between 0 and 6.")
            continue

        # Prepare input

        input_data = pd.DataFrame([{
            "Hours_Studied": hours,
            "Attendance": attendance,
            "Sleep_Hours": sleep,
            "Previous_Scores": previous,
            "Tutoring_Sessions": tutoring,
            "Physical_Activity": activity
        }])

        # Predict marks

        predicted_marks = model.predict(input_data)[0]

        predicted_marks = max(0, min(100, predicted_marks))

        grade = calculate_grade(predicted_marks)

        suggestions = recommendation(
            predicted_marks,
            attendance,
            hours
        )

        # Display report

        print("\n==========================================")
        print("             STUDENT REPORT")
        print("==========================================")

        print("Weekly Study Hours:", hours)
        print("Attendance:", attendance, "%")
        print("Daily Sleep Hours:", sleep)
        print("Previous Score:", previous)
        print("Tutoring Sessions:", tutoring)
        print("Weekly Physical Activity:", activity)

        print("\nPredicted Exam Score:",
              round(predicted_marks, 2), "/100")

        print("Grade:", grade)

        print("\nSTUDY RECOMMENDATIONS")

        for suggestion in suggestions:
            print("-", suggestion)

        print("\n==========================================")

    except ValueError:

        print("\nInvalid input! Please enter valid numbers.")

print("\nThank you for using Student Marks Prediction!")
