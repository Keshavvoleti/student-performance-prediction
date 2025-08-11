# # Flask app entry point
# from flask import Flask, render_template, request
# from src.pipeline.predict_pipeline import predict_performance, load_model

# app = Flask(__name__, template_folder='templates')

# # Load model only once when the app starts
# model = load_model('models/rmhnn_final.pt')  # Adjust path if needed

# @app.route('/')
# def index():
#     return render_template('index.html')

# @app.route('/predict', methods=['POST'])
# def predict():
#     try:
#         # Collect and process form data
#         gender = 1 if request.form['gender'] == 'male' else 0
#         age = float(request.form['age'])
#         parental_education = request.form['parental_education'].lower()

#         # Mapping for parental education level to numeric values
#         education_map = {
#             "some high school": 0, "high school": 1, "some college": 2,
#             "associate's degree": 3, "bachelor's degree": 4, "master's degree": 5
#         }
#         education_level = education_map.get(parental_education, 0)  # Default to 0 if not found

#         # Retrieve other input fields and ensure conversion to appropriate types
#         attendance = float(request.form['attendance'])
#         studytime = float(request.form['studytime'])
#         math_score = float(request.form['math_score'])
#         reading_score = float(request.form['reading_score'])
        
#         # Calculate exam score as an average of math and reading scores
#         exam_score = (math_score + reading_score) / 2

#         # Prepare input data for prediction
#         input_data = [[gender, age, education_level, attendance, studytime, exam_score]]

#         # Predict performance using the model
#         predicted_class, confidence = predict_performance(model, input_data)

#         # Define categories for prediction results
#         categories = ['At Risk', 'Average', 'Good']
#         prediction_label = categories[predicted_class]

#         # Render the result on the result page
#         return render_template('result.html', prediction=prediction_label, confidence=confidence)

#     except KeyError as e:
#         # Handle missing form data gracefully
#         return f"Missing data: {str(e)}. Please check your input and try again."
#     except ValueError as e:
#         # Handle invalid type conversion gracefully (e.g., non-numeric inputs)
#         return f"Invalid input: {str(e)}. Please enter valid numbers."
#     except Exception as e:
#         # Generic error handler
#         return f"Something went wrong: {str(e)}"

# if __name__ == '__main__':
#     app.run(debug=True)


# # # from flask import Flask, render_template, request
# # # from src.pipeline.predict_pipeline import predict_performance, load_model

# # # app = Flask(__name__, template_folder='templates')

# # # # Load model only once when the app starts
# # # model = load_model('models/rmhnn_final.pt')  # Update path if needed

# # # @app.route('/')
# # # def index():
# # #     return render_template('index.html')

# # # @app.route('/predict', methods=['POST'])
# # # def predict():
# # #     try:
# # #         # Get form values
# # #         gender = 1 if request.form['gender'].lower() == 'male' else 0
# # #         age = float(request.form['age'])
# # #         parental_education = request.form['parental_education'].lower()
# # #         attendance = float(request.form['attendance'])
# # #         studytime = float(request.form['studytime'])
# # #         math_score = float(request.form['math_score'])
# # #         reading_score = float(request.form['reading_score'])

# # #         # Map parental education to numerical value
# # #         education_map = {
# # #             "some high school": 0,
# # #             "high school": 1,
# # #             "some college": 2,
# # #             "associate's degree": 3,
# # #             "bachelor's degree": 4,
# # #             "master's degree": 5
# # #         }
# # #         education_level = education_map.get(parental_education, 0)

# # #         # Calculate average exam score
# # #         exam_score = (math_score + reading_score) / 2

# # #         # Ensure the feature order matches what the model expects
# # #         input_data = [[exam_score, studytime, attendance, education_level, age, gender]]

# # #         # Predict
# # #         predicted_class, confidence = predict_performance(model, input_data)

# # #         # Class labels
# # #         categories = ['At Risk', 'Average', 'Good']
# # #         prediction_label = categories[predicted_class]

# # #         # Return result
# # #         return render_template('result.html',
# # #                                prediction=prediction_label,
# # #                                confidence=f"{confidence * 100:.2f}%")

# # #     except KeyError as e:
# # #         return f"Missing data: {str(e)}. Please check your input and try again."
# # #     except ValueError as e:
# # #         return f"Invalid input: {str(e)}. Please enter valid numbers."
# # #     except Exception as e:
# # #         return f"Something went wrong: {str(e)}"

# # # if __name__ == '__main__':
# # #     app.run(debug=True)


# # from flask import Flask, render_template, request
# # from src.pipeline.predict_pipeline import predict_performance, load_model

# # app = Flask(__name__, template_folder='templates')

# # # Load model at start
# # model = load_model('models/rmhnn_final.pt')  # Adjust path as needed

# # @app.route('/')
# # def index():
# #     return render_template('index.html')

# # @app.route('/predict', methods=['POST'])
# # def predict():
# #     try:
# #         # Get form inputs
# #         gender = 1 if request.form['gender'].lower() == 'male' else 0
# #         age = float(request.form['age'])
# #         parental_education = request.form['parental_education'].lower()
# #         attendance = float(request.form['attendance'])
# #         studytime = float(request.form['studytime'])
# #         math_score = float(request.form['math_score'])
# #         reading_score = float(request.form['reading_score'])

# #         # Map parental education
# #         education_map = {
# #             "some high school": 0,
# #             "high school": 1,
# #             "some college": 2,
# #             "associate's degree": 3,
# #             "bachelor's degree": 4,
# #             "master's degree": 5
# #         }
# #         education_level = education_map.get(parental_education, 0)

# #         # Average score
# #         exam_score = (math_score + reading_score) / 2

# #         # Ensure feature order matches training: [exam_score, studytime, attendance, education_level, age, gender]
# #         input_data = [[exam_score, studytime, attendance, education_level, age, gender]]

# #         # Predict
# #         predicted_class, confidence = predict_performance(model, input_data)

# #         # Label mapping
# #         categories = ['At Risk', 'Average', 'Good']
# #         prediction_label = categories[predicted_class]

# #         # Format confidence
# #         confidence_percent = float(confidence) * 100

# #         return render_template('result.html',
# #                                prediction=prediction_label,
# #                                confidence=f"{confidence_percent:.2f}%")

# #     except KeyError as e:
# #         return f"Missing input: {str(e)}"
# #     except ValueError as e:
# #         return f"Invalid input type: {str(e)}"
# #     except Exception as e:
# #         return f"Unexpected error: {str(e)}"

# # if __name__ == '__main__':
# #     app.run(debug=True)


# from flask import Flask, render_template, request
# from src.pipeline.predict_pipeline import predict_performance, load_model

# app = Flask(__name__, template_folder='templates')

# # Load model at startup
# model = load_model("student_performance_prediction/models/rmhnn_final.pt")


# @app.route('/')
# def index():
#     return render_template('index.html')


# @app.route('/predict', methods=['POST'])
# def predict():
#     try:
#         # Encode categorical inputs
#         gender = 1 if request.form['gender'] == 'male' else 0

#         race_map = {
#             'group A': 0,
#             'group B': 1,
#             'group C': 2,
#             'group D': 3,
#             'group E': 4
#         }
#         race = race_map[request.form['race']]

#         parent_map = {
#             "some high school": 0,
#             "high school": 1,
#             "some college": 2,
#             "associate's degree": 3,
#             "bachelor's degree": 4,
#             "master's degree": 5
#         }
#         parent = parent_map[request.form['parental_education']]

#         lunch = 1 if request.form['lunch'] == 'standard' else 0
#         prep = 1 if request.form['prep'] == 'completed' else 0

#         # Numerical inputs
#         math = float(request.form['math_score'])
#         reading = float(request.form['reading_score'])
#         writing = float(request.form['writing_score'])

#         # Combine features into model input
#         input_vector = [[gender, race, parent, lunch, prep, math, reading, writing]]
#         print("🧪 Input Vector:", input_vector)

#         # Predict
#         predicted_class, confidence = predict_performance(model, input_vector)
#         print("✅ Prediction:", predicted_class, "| Confidence:", confidence)

#         categories = ['At Risk', 'Average', 'Good']
#         prediction_text = categories[predicted_class]

#         return render_template('result.html',
#                                prediction=prediction_text,
#                                confidence=round(confidence * 100, 2))

#     except Exception as e:
#         return f"❌ Error during prediction: {str(e)}"


# if __name__ == '__main__':
#     app.run(debug=True)



# from flask import Flask, render_template, request
# from src.pipeline.predict_pipeline import predict_performance, load_model
# import csv
# import os

# app = Flask(__name__, template_folder='templates')

# # Load model at startup
# model = load_model("student_performance_prediction/models/rmhnn_final.pt")


# @app.route('/')
# def index():
#     return render_template('index.html')


# @app.route('/predict', methods=['POST'])
# def predict():
#     try:
#         # Encode categorical inputs
#         gender = 1 if request.form['gender'] == 'male' else 0

#         race_map = {
#             'group A': 0,
#             'group B': 1,
#             'group C': 2,
#             'group D': 3,
#             'group E': 4
#         }
#         race = race_map[request.form['race']]

#         parent_map = {
#             "some high school": 0,
#             "high school": 1,
#             "some college": 2,
#             "associate's degree": 3,
#             "bachelor's degree": 4,
#             "master's degree": 5
#         }
#         parent = parent_map[request.form['parental_education']]

#         lunch = 1 if request.form['lunch'] == 'standard' else 0
#         prep = 1 if request.form['prep'] == 'completed' else 0

#         # Numerical inputs
#         math = float(request.form['math_score'])
#         reading = float(request.form['reading_score'])
#         writing = float(request.form['writing_score'])

#         # Combine features into model input
#         input_vector = [[gender, race, parent, lunch, prep, math, reading, writing]]
#         print("🧪 Input Vector:", input_vector)

#         # Predict
#         predicted_class, confidence = predict_performance(model, input_vector)
#         print("✅ Prediction:", predicted_class, "| Confidence:", confidence)

#         categories = ['At Risk', 'Average', 'Good']
#         prediction_text = categories[predicted_class]

#         # === Log to CSV ===
#         log_path = "student_performance_prediction/prediction_logs.csv"
#         with open(log_path, "a", newline="") as f:
#             writer = csv.writer(f)
#             if os.stat(log_path).st_size == 0:
#                 writer.writerow(["Gender", "Race", "Parental_Education", "Lunch", "Prep",
#                                  "Math", "Reading", "Writing", "Prediction", "Confidence"])
#             writer.writerow([
#                 gender, race, parent, lunch, prep,
#                 math, reading, writing,
#                 prediction_text, round(confidence * 100, 2)
#             ])

#         return render_template('result.html',
#                                prediction=prediction_text,
#                                confidence=round(confidence * 100, 2))

#     except Exception as e:
#         return f"❌ Error during prediction: {str(e)}"


# @app.route('/dashboard')
# def dashboard():
#     history = []
#     log_path = "student_performance_prediction/prediction_logs.csv"
#     try:
#         with open(log_path, newline='') as csvfile:
#             reader = csv.reader(csvfile)
#             next(reader)  # Skip header
#             for row in reader:
#                 history.append(row)
#     except FileNotFoundError:
#         history = []

#     return render_template("dashboard.html", history=history)


# if __name__ == '__main__':
#     app.run(debug=True)






# from flask import Flask, render_template, request
# from src.pipeline.predict_pipeline import predict_performance, load_model
# import csv
# import os
# from datetime import datetime

# app = Flask(__name__, template_folder='templates')

# # Load the model
# model = load_model("student_performance_prediction/models/rmhnn_final.pt")

# # === Home Page ===
# @app.route('/')
# def home():
#     return render_template("home.html")

# # === Predict Form Page ===
# @app.route('/predict-form')
# def show_predict_form():
#     return render_template("predict_form.html")

# # === Prediction Handler ===
# @app.route('/predict', methods=['POST'])
# def predict():
#     try:
#         # Collect inputs
#         name = request.form['name']
#         attendance = float(request.form['attendance'])
#         gender = 1 if request.form['gender'] == 'male' else 0

#         race_map = {
#             'group A': 0, 'group B': 1, 'group C': 2, 'group D': 3, 'group E': 4
#         }
#         race = race_map[request.form['race']]

#         parent_map = {
#             "some high school": 0, "high school": 1, "some college": 2,
#             "associate's degree": 3, "bachelor's degree": 4, "master's degree": 5
#         }
#         parent = parent_map[request.form['parental_education']]

#         lunch = 1 if request.form['lunch'] == 'standard' else 0
#         prep = 1 if request.form['prep'] == 'completed' else 0

#         math = float(request.form['math_score'])
#         reading = float(request.form['reading_score'])
#         writing = float(request.form['writing_score'])

#         input_vector = [[gender, race, parent, lunch, prep, math, reading, writing]]
#         predicted_class, confidence = predict_performance(model, input_vector)

#         categories = ['At Risk', 'Average', 'Good']
#         prediction_text = categories[predicted_class]
#         timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

#         # === Store to CSV ===
#         log_path = "student_performance_prediction/prediction_logs.csv"
#         with open(log_path, "a", newline="") as f:
#             writer = csv.writer(f)
#             if os.stat(log_path).st_size == 0:
#                 writer.writerow(["Name", "Gender", "Race", "Parental_Education", "Lunch", "Prep",
#                                  "Attendance", "Math", "Reading", "Writing",
#                                  "Prediction", "Confidence", "Timestamp"])
#             writer.writerow([
#                 name, request.form['gender'], request.form['race'], request.form['parental_education'],
#                 request.form['lunch'], request.form['prep'], attendance,
#                 math, reading, writing, prediction_text,
#                 round(confidence * 100, 2), timestamp
#             ])

#         return render_template('result.html',
#                                prediction=prediction_text,
#                                confidence=round(confidence * 100, 2))

#     except Exception as e:
#         return f"❌ Error during prediction: {str(e)}"

# # === Dashboard Page ===
# @app.route('/dashboard')
# def dashboard():
#     history = []
#     log_path = "student_performance_prediction/prediction_logs.csv"
#     try:
#         with open(log_path, newline='') as csvfile:
#             reader = csv.reader(csvfile)
#             next(reader)
#             for row in reader:
#                 history.append(row)
#     except FileNotFoundError:
#         history = []
#     return render_template("dashboard.html", history=history)

# # === Run the App ===
# if __name__ == '__main__':
#     app.run(debug=True)


# from flask import Flask, render_template, request
# import os
# import csv
# from datetime import datetime

# @app.route('/predict', methods=['POST'])
# def predict():
#     try:
#         # Import inside the route to avoid circular import on app startup
#         from src.pipeline.predict_pipeline import predict_performance

#         # Collect form inputs
#         name = request.form['name']
#         attendance = float(request.form['attendance'])
#         gender = request.form['gender']
#         race = request.form['race']
#         parent = request.form['parental_education']
#         lunch = request.form['lunch']
#         prep = request.form['prep']
#         math = float(request.form['math_score'])
#         reading = float(request.form['reading_score'])
#         writing = float(request.form['writing_score'])

#         # Prepare input as dictionary
#         input_dict = {
#             "gender": [gender],
#             "race/ethnicity": [race],
#             "parental level of education": [parent],
#             "lunch": [lunch],
#             "test preparation course": [prep],
#             "math score": [math],
#             "reading score": [reading],
#             "writing score": [writing]
#         }

#         # Run prediction using ML model
#         pred_class, confidence = predict_performance(input_dict)
#         categories = ['At Risk', 'Average', 'Good']
#         prediction_text = categories[pred_class]

#         # Log prediction to CSV
#         import csv
#         from datetime import datetime

#         log_path = "student_performance_prediction/prediction_logs.csv"
#         with open(log_path, "a", newline="") as f:
#             writer = csv.writer(f)
#             if os.stat(log_path).st_size == 0:
#                 writer.writerow(["Name", "Gender", "Race", "Parental_Education", "Lunch", "Prep",
#                                  "Attendance", "Math", "Reading", "Writing",
#                                  "Prediction", "Confidence", "Timestamp"])
#             writer.writerow([
#                 name, gender, race, parent, lunch, prep, attendance,
#                 math, reading, writing,
#                 prediction_text, round(confidence * 100, 2),
#                 datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#             ])

#         return render_template('result.html',
#                                prediction=prediction_text,
#                                confidence=round(confidence * 100, 2))

#     except Exception as e:
#         return f"❌ Error during prediction: {str(e)}"






from flask import Flask, render_template, request
import os
import csv
from datetime import datetime
from src.pipeline.predict_pipeline import predict_performance

app = Flask(__name__, template_folder='templates')


# === Home Page with Buttons ===
@app.route('/')
def home():
    return render_template("home.html")


# === Form Page (with inputs) ===
@app.route('/predict-form')
def show_predict_form():
    return render_template("predict_form.html")


# === Prediction Logic ===
@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Collect form inputs
        name = request.form['name']
        attendance = float(request.form['attendance'])
        gender = request.form['gender']
        race = request.form['race']
        parent = request.form['parental_education']
        lunch = request.form['lunch']
        prep = request.form['prep']
        math = float(request.form['math_score'])
        reading = float(request.form['reading_score'])
        writing = float(request.form['writing_score'])

        # Format input for model
        input_dict = {
            "gender": [gender],
            "race/ethnicity": [race],
            "parental level of education": [parent],
            "lunch": [lunch],
            "test preparation course": [prep],
            "math score": [math],
            "reading score": [reading],
            "writing score": [writing]
        }

        # Predict using ML model
        pred_class, confidence = predict_performance(input_dict)
        categories = ['At Risk', 'Average', 'Good']
        prediction_text = categories[pred_class]

        # Save to CSV log
        log_path = "student_performance_prediction/prediction_logs.csv"
        with open(log_path, "a", newline="") as f:
            writer = csv.writer(f)
            if os.stat(log_path).st_size == 0:
                writer.writerow(["Name", "Gender", "Race", "Parental_Education", "Lunch", "Prep",
                                 "Attendance", "Math", "Reading", "Writing",
                                 "Prediction", "Confidence", "Timestamp"])
            writer.writerow([
                name, gender, race, parent, lunch, prep, attendance,
                math, reading, writing,
                prediction_text, round(confidence * 100, 2),
                datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ])

        return render_template('result.html',
                               prediction=prediction_text,
                               confidence=round(confidence * 100, 2))

    except Exception as e:
        return f"❌ Error during prediction: {str(e)}"


# === Admin Dashboard to View CSV Log ===
@app.route('/dashboard')
def dashboard():
    history = []
    log_path = "student_performance_prediction/prediction_logs.csv"
    try:
        with open(log_path, newline='') as csvfile:
            reader = csv.reader(csvfile)
            next(reader)
            for row in reader:
                history.append(row)
    except FileNotFoundError:
        history = []

    return render_template("dashboard.html", history=history)


# === Flask App Runner ===
if __name__ == '__main__':
    app.run(debug=True)
