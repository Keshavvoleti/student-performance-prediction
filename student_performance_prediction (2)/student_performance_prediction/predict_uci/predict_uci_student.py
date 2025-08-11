
# import pandas as pd
# import torch
# import torch.nn as nn
# from src.pipeline.predict_pipeline import load_model, predict_performance

# # === Step 1: Load the UCI dataset ===
# df = pd.read_csv("student_performance_prediction/datasets/student-mat.csv")  # Replace with your uploaded filename

# # === Step 2: Preprocess and align features ===
# # Convert gender
# df['gender'] = df['sex'].map({'M': 'male', 'F': 'female'})

# # Convert parental education (Medu: 0–4)
# medu_map = {
#     0: 'none',
#     1: 'some high school',
#     2: 'high school',
#     3: "bachelor's degree",
#     4: "master's degree"
# }
# df['parental level of education'] = df['Medu'].map(medu_map)

# # Add placeholder values for other fields
# df['race/ethnicity'] = 'group B'  # Fixed group
# df['lunch'] = 'standard'
# df['test preparation course'] = 'completed'

# # Use G1, G2, G3 as subject scores
# df['math score'] = df['G1']
# df['reading score'] = df['G2']
# df['writing score'] = df['G3']

# # Keep only relevant fields
# df_model_input = df[[
#     'gender', 'race/ethnicity', 'parental level of education',
#     'lunch', 'test preparation course',
#     'math score', 'reading score', 'writing score'
# ]]

# # === Step 3: Apply encoding to match model format ===
# gender_map = {"male": 1, "female": 0}
# race_map = {'group A': 0, 'group B': 1, 'group C': 2, 'group D': 3, 'group E': 4}
# parent_map = {
#     "none": 0, "some high school": 1, "high school": 2,
#     "some college": 3, "associate's degree": 4,
#     "bachelor's degree": 5, "master's degree": 6
# }
# lunch_map = {"free/reduced": 0, "standard": 1}
# prep_map = {"none": 0, "completed": 1}

# df_model_input['gender'] = df_model_input['gender'].map(gender_map)
# df_model_input['race/ethnicity'] = df_model_input['race/ethnicity'].map(race_map)
# df_model_input['parental level of education'] = df_model_input['parental level of education'].map(parent_map)
# df_model_input['lunch'] = df_model_input['lunch'].map(lunch_map)
# df_model_input['test preparation course'] = df_model_input['test preparation course'].map(prep_map)

# # === Step 4: Load model ===
# model_path = "student_performance_prediction/models/rmhnn_final.pt"
# model = load_model(model_path)

# # === Step 5: Predict for each student ===
# results = []
# for _, row in df_model_input.iterrows():
#     input_vector = [row.tolist()]
#     pred_class, conf = predict_performance(model, input_vector)
#     results.append((['At Risk', 'Average', 'Good'][pred_class], round(conf * 100, 2)))

# # === Step 6: Attach predictions to original data ===
# df_output = df.copy()
# df_output['Predicted Category'] = [r[0] for r in results]
# df_output['Confidence (%)'] = [r[1] for r in results]

# # === Step 7: Save or display ===
# df_output.to_csv("uci_predictions_output.csv", index=False)
# print("✅ Predictions saved to uci_predictions_output.csv")
# print(df_output[['sex', 'age', 'G1', 'G2', 'G3', 'Predicted Category', 'Confidence (%)']].head())



from flask import Flask, render_template, request
import pandas as pd
import torch
import csv
import os

from src.pipeline.predict_pipeline import load_model, predict_performance

app = Flask(__name__, template_folder='../templates')

# === Load model or dummy logic ===
model_path = "student_performance_prediction/models/rmhnn_final.pt"
model = load_model(model_path)

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/predict-dataset')
def predict_dataset():
    # === Step 1: Load Dataset ===
    df = pd.read_csv("student_performance_prediction/datasets/student-mat.csv")

    # === Step 2: Preprocess ===
    df['gender'] = df['sex'].map({'M': 'male', 'F': 'female'})

    medu_map = {
        0: 'none',
        1: 'some high school',
        2: 'high school',
        3: "bachelor's degree",
        4: "master's degree"
    }
    df['parental level of education'] = df['Medu'].map(medu_map)

    df['race/ethnicity'] = 'group B'
    df['lunch'] = 'standard'
    df['test preparation course'] = 'completed'

    df['math score'] = df['G1']
    df['reading score'] = df['G2']
    df['writing score'] = df['G3']

    df_model_input = df[[
        'gender', 'race/ethnicity', 'parental level of education',
        'lunch', 'test preparation course',
        'math score', 'reading score', 'writing score'
    ]]

    # === Step 3: Encode ===
    gender_map = {"male": 1, "female": 0}
    race_map = {'group A': 0, 'group B': 1, 'group C': 2, 'group D': 3, 'group E': 4}
    parent_map = {
        "none": 0, "some high school": 1, "high school": 2,
        "some college": 3, "associate's degree": 4,
        "bachelor's degree": 5, "master's degree": 6
    }
    lunch_map = {"free/reduced": 0, "standard": 1}
    prep_map = {"none": 0, "completed": 1}

    df_model_input['gender'] = df_model_input['gender'].map(gender_map)
    df_model_input['race/ethnicity'] = df_model_input['race/ethnicity'].map(race_map)
    df_model_input['parental level of education'] = df_model_input['parental level of education'].map(parent_map)
    df_model_input['lunch'] = df_model_input['lunch'].map(lunch_map)
    df_model_input['test preparation course'] = df_model_input['test preparation course'].map(prep_map)

    # === Step 4: Predict ===
    results = []
    for _, row in df_model_input.iterrows():
        input_vector = [row.tolist()]
        pred_class, conf = predict_performance(model, input_vector)
        results.append((['At Risk', 'Average', 'Good'][pred_class], round(conf * 100, 2)))

    # === Step 5: Save to File ===
    df_output = df.copy()
    df_output['Predicted Category'] = [r[0] for r in results]
    df_output['Confidence (%)'] = [r[1] for r in results]
    df_output.to_csv("uci_predictions_output.csv", index=False)

    # === Step 6: Log to CSV for Dashboard ===
    log_path = "student_performance_prediction/prediction_logs.csv"
    with open(log_path, "a", newline="") as f:
        writer = csv.writer(f)
        if os.stat(log_path).st_size == 0:
            writer.writerow(["Gender", "Race", "Parental_Education", "Lunch", "Prep",
                             "Math", "Reading", "Writing", "Prediction", "Confidence"])
        for i, row in df_model_input.iterrows():
            result = results[i]
            writer.writerow([
                row['gender'], row['race/ethnicity'], row['parental level of education'],
                row['lunch'], row['test preparation course'],
                row['math score'], row['reading score'], row['writing score'],
                result[0], result[1]
            ])

    print("✅ Predictions saved to uci_predictions_output.csv")
    return "Dataset predictions complete and saved."


@app.route('/dashboard')
def dashboard():
    history = []
    log_path = "student_performance_prediction/prediction_logs.csv"
    try:
        with open(log_path, newline='') as csvfile:
            reader = csv.reader(csvfile)
            next(reader)  # skip header
            for row in reader:
                history.append(row)
    except FileNotFoundError:
        history = []

    return render_template("dashboard.html", history=history)


if __name__ == '__main__':
    app.run(debug=True)
