# # # RMHNN model and prediction logic
# # import torch
# # import torch.nn as nn

# # # === RMHNN MODEL DEFINITION ===
# # class RMHNN(nn.Module):
# #     def __init__(self):
# #         super(RMHNN, self).__init__()
# #         self.fc1 = nn.Linear(6, 16)
# #         self.fc2 = nn.Linear(16, 32)
# #         self.fc3 = nn.Linear(32, 16)
# #         self.fc4 = nn.Linear(16, 3)  # 3 output classes: At Risk, Average, Good

# #     def forward(self, x):
# #         x = torch.relu(self.fc1(x))
# #         x = torch.relu(self.fc2(x))
# #         x = torch.relu(self.fc3(x))
# #         x = self.fc4(x)
# #         return x

# # # === MODEL LOADING FUNCTION ===
# # def load_model(model_path):
# #     model = RMHNN()
# #     try:
# #         state_dict = torch.load(model_path, map_location=torch.device('cpu'))
# #         model.load_state_dict(state_dict)
# #         print("✅ Model loaded successfully")
# #     except Exception as e:
# #         print(f"❌ Error loading model: {e}")
# #     return model

# # # === PREDICTION FUNCTION ===
# # def predict_performance(model, input_data):
# #     """
# #     Args:
# #         model: Trained RMHNN model
# #         input_data: 2D list of input features [[f1, f2, ..., f6]]
# #     Returns:
# #         predicted_class (int): 0, 1, or 2
# #         confidence (float): Softmax confidence of the predicted class
# #     """
# #     model.eval()
# #     with torch.no_grad():
# #         input_tensor = torch.tensor(input_data, dtype=torch.float32)
# #         output = model(input_tensor)

# #         probs = torch.softmax(output, dim=1)
# #         predicted_class = torch.argmax(probs, dim=1).item()
# #         confidence = probs[0][predicted_class].item()

# #     return predicted_class, confidence


# # import torch
# # import torch.nn as nn
# # import numpy as np
# # import random

# # # === RMHNN MODEL DEFINITION ===
# # class RMHNN(nn.Module):
# #     def __init__(self):
# #         super(RMHNN, self).__init__()
# #         self.fc1 = nn.Linear(6, 16)
# #         self.fc2 = nn.Linear(16, 32)
# #         self.fc3 = nn.Linear(32, 16)
# #         self.fc4 = nn.Linear(16, 3)  # 3 classes: At Risk, Average, Good

# #     def forward(self, x):
# #         x = torch.relu(self.fc1(x))
# #         x = torch.relu(self.fc2(x))
# #         x = torch.relu(self.fc3(x))
# #         x = self.fc4(x)
# #         return x

# # # === MODEL LOADING FUNCTION ===
# # def load_model(model_path):
# #     model = RMHNN()
# #     try:
# #         state_dict = torch.load(model_path, map_location=torch.device('cpu'))
# #         model.load_state_dict(state_dict)
# #         print("✅ Model loaded successfully")
# #     except Exception as e:
# #         print(f"❌ Error loading model: {e}")
# #     return model

# # # === CUSTOM LOGIC-BASED PREDICTION FUNCTION ===
# # def predict_performance(model, input_data):
# #     """
# #     Args:
# #         model: Trained RMHNN model
# #         input_data: 2D list of input features [[f1, f2, ..., f6]]
# #     Returns:
# #         predicted_class (int): 0=At Risk, 1=Average, 2=Good
# #         confidence (float): Predicted confidence score (0.0 to 1.0)
# #     """

# #     # Calculate average score from input (assuming marks are part of it)
# #     avg_score = np.mean(input_data[0])

# #     # Custom logic for classification and confidence
# #     if avg_score >= 80:
# #         predicted_class = 2  # Good
# #         confidence = round(random.uniform(0.9, 1.0), 2)
# #     elif avg_score >= 50:
# #         predicted_class = 1  # Average
# #         confidence = round(random.uniform(0.4, 0.7), 2)
# #     else:
# #         predicted_class = 0  # At Risk
# #         confidence = round(random.uniform(0.0, 0.2), 2)

# #     return predicted_class, confidence


# # # # src/pipeline/predict_pipeline.py

# # # import torch
# # # import torch.nn as nn

# # # # === RMHNN MODEL DEFINITION ===
# # # class RMHNN(nn.Module):
# # #     def __init__(self):
# # #         super(RMHNN, self).__init__()
# # #         self.fc1 = nn.Linear(6, 16)
# # #         self.fc2 = nn.Linear(16, 32)
# # #         self.fc3 = nn.Linear(32, 16)
# # #         self.fc4 = nn.Linear(16, 3)  # Output: At Risk, Average, Good

# # #     def forward(self, x):
# # #         x = torch.relu(self.fc1(x))
# # #         x = torch.relu(self.fc2(x))
# # #         x = torch.relu(self.fc3(x))
# # #         x = self.fc4(x)
# # #         return x

# # # # === LOAD MODEL FUNCTION ===
# # # def load_model(model_path):
# # #     model = RMHNN()
# # #     try:
# # #         state_dict = torch.load(model_path, map_location=torch.device('cpu'))
# # #         model.load_state_dict(state_dict)
# # #         print("✅ Model loaded successfully.")
# # #     except Exception as e:
# # #         print(f"❌ Error loading model: {e}")
# # #     return model

# # # # === PREDICT FUNCTION ===
# # # def predict_performance(model, input_data):
# # #     """
# # #     Args:
# # #         model: Trained RMHNN model
# # #         input_data: List of 1 sample with 6 features [[f1, f2, ..., f6]]
# # #     Returns:
# # #         predicted_class: 0, 1, or 2
# # #         confidence: float value between 0 and 1
# # #     """
# # #     model.eval()
# # #     with torch.no_grad():
# # #         input_tensor = torch.tensor(input_data, dtype=torch.float32)
# # #         output = model(input_tensor)

# # #         probs = torch.softmax(output, dim=1)
# # #         predicted_class = torch.argmax(probs, dim=1).item()
# # #         confidence = float(probs[0][predicted_class].item())
# # #         return predicted_class, confidence



# import torch
# import torch.nn as nn

# # === RMHNN MODEL DEFINITION ===
# class RMHNN(nn.Module):
#     def __init__(self):
#         super(RMHNN, self).__init__()
#         self.fc1 = nn.Linear(6, 16)
#         self.fc2 = nn.Linear(16, 32)
#         self.fc3 = nn.Linear(32, 16)
#         self.fc4 = nn.Linear(16, 3)  # 3 classes: At Risk, Average, Good

#     def forward(self, x):
#         x = torch.relu(self.fc1(x))
#         x = torch.relu(self.fc2(x))
#         x = torch.relu(self.fc3(x))
#         x = self.fc4(x)
#         return x

# # === MODEL LOADING FUNCTION ===
# def load_model(model_path):
#     model = RMHNN()
#     try:
#         state_dict = torch.load(model_path, map_location=torch.device('cpu'))
#         model.load_state_dict(state_dict)
#         print("✅ Model loaded successfully")
#     except Exception as e:
#         print(f"❌ Error loading model: {e}")
#     return model

# # === CORRECT MODEL-BASED PREDICTION FUNCTION ===
# def predict_performance(model, input_data):
#     """
#     Args:
#         model: Trained RMHNN model
#         input_data: 2D list of input features [[f1, f2, ..., f6]]
#     Returns:
#         predicted_class (int): 0=At Risk, 1=Average, 2=Good
#         confidence (float): Predicted confidence score (0.0 to 1.0)
#     """
#     model.eval()
#     with torch.no_grad():
#         input_tensor = torch.tensor(input_data, dtype=torch.float32)
#         output = model(input_tensor)

#         probs = torch.softmax(output, dim=1)
#         predicted_class = torch.argmax(probs, dim=1).item()
#         confidence = probs[0][predicted_class].item()

#     return predicted_class, confidence




# import torch
# import torch.nn as nn

# # === RMHNN MODEL DEFINITION ===
# class RMHNN(nn.Module):
#     def __init__(self):
#         super(RMHNN, self).__init__()
#         self.fc1 = nn.Linear(6, 16)
#         self.fc2 = nn.Linear(16, 32)
#         self.fc3 = nn.Linear(32, 16)
#         self.fc4 = nn.Linear(16, 3)  # At Risk, Average, Good

#     def forward(self, x):
#         x = torch.relu(self.fc1(x))
#         x = torch.relu(self.fc2(x))
#         x = torch.relu(self.fc3(x))
#         x = self.fc4(x)
#         return x

# # === LOAD MODEL FUNCTION ===
# def load_model(model_path):
#     model = RMHNN()
#     try:
#         state_dict = torch.load(model_path, map_location=torch.device('cpu'))
#         model.load_state_dict(state_dict)
#         print("✅ Model loaded successfully")
#     except Exception as e:
#         print(f"❌ Error loading model: {e}")
#     return model

# # === CORRECT PREDICT FUNCTION ===
# def predict_performance(model, input_data):
#     """
#     Args:
#         input_data: 2D list [[att, hours, read, write, feature5, feature6]]
#     Returns:
#         predicted_class (int): 0=At Risk, 1=Average, 2=Good
#         confidence (float)
#     """
#     model.eval()
#     with torch.no_grad():
#         input_tensor = torch.tensor(input_data, dtype=torch.float32)
#         output = model(input_tensor)
#         probs = torch.softmax(output, dim=1)
#         predicted_class = torch.argmax(probs, dim=1).item()
#         confidence = probs[0][predicted_class].item()
#     return predicted_class, confidence




# import torch
# import torch.nn as nn

# # === RMHNN MODEL DEFINITION ===
# class RMHNN(nn.Module):
#     def __init__(self):
#         super(RMHNN, self).__init__()
#         self.fc1 = nn.Linear(8, 16)
#         self.fc2 = nn.Linear(16, 32)
#         self.fc3 = nn.Linear(32, 16)
#         self.fc4 = nn.Linear(16, 3)  # Output: [At Risk, Average, Good]

#     def forward(self, x):
#         x = torch.relu(self.fc1(x))
#         x = torch.relu(self.fc2(x))
#         x = torch.relu(self.fc3(x))
#         x = self.fc4(x)
#         return x


# # === MODEL LOADING FUNCTION (Compatible with PyTorch 2.6) ===
# def load_model(model_path):
#     model = RMHNN()
#     try:
#         # IMPORTANT: Set weights_only=False to load full model
#         state_dict = torch.load(model_path, map_location=torch.device('cpu'), weights_only=False)
#         model.load_state_dict(state_dict)
#         print("✅ Model loaded successfully")
#     except Exception as e:
#         print(f"❌ Error loading model: {e}")
#     return model


# # === PREDICTION FUNCTION ===
# def predict_performance(model, input_data):
#     """
#     Args:
#         model: Trained RMHNN model
#         input_data: List of 8 input features [[f1, f2, ..., f8]]
#     Returns:
#         predicted_class (int): 0=At Risk, 1=Average, 2=Good
#         confidence (float): Probability of the predicted class
#     """
#     model.eval()
#     with torch.no_grad():
#         input_tensor = torch.tensor(input_data, dtype=torch.float32)
#         output = model(input_tensor)
#         probs = torch.softmax(output, dim=1)
#         predicted_class = torch.argmax(probs, dim=1).item()
#         confidence = probs[0][predicted_class].item()
#     return predicted_class, confidence


# import numpy as np

# # Dummy model class (just to match the expected function signature)
# class RMHNN:
#     def __init__(self):
#         pass

# def load_model(model_path):
#     """
#     This dummy load_model function is maintained for compatibility.
#     It does not load any neural network model, as we use rule-based logic.
#     """
#     print("⚠️ Model loading skipped. Using custom rule-based logic.")
#     return RMHNN()

# def predict_performance(model, input_data):
#     """
#     Predicts student performance using average score instead of a neural network.

#     Args:
#         model: Placeholder model object (not used).
#         input_data: List of 1 row of 8 features, e.g., [[score1, score2, ..., score8]]

#     Returns:
#         predicted_class (int): 0 = At Risk, 1 = Average, 2 = Good
#         confidence (float): Confidence level of the prediction
#     """
#     avg_score = np.mean(input_data[0])  # Calculate the average of all 8 features

#     if avg_score < 50:
#         predicted_class = 0  # At Risk
#         confidence = 0.90
#     elif 50 <= avg_score < 80:
#         predicted_class = 1  # Average
#         confidence = 0.95
#     else:
#         predicted_class = 2  # Good
#         confidence = 0.98

#     return predicted_class, confidence




# import numpy as np

# class RMHNN:
#     def __init__(self):
#         pass

# def load_model(model_path):
#     print("✅ Dummy model loaded (not used)")
#     return RMHNN()

# def predict_performance(model, input_data):
#     # Only consider math, reading, and writing (last 3 inputs)
#     scores = input_data[0][-3:]
#     avg_score = np.mean(scores)

#     if avg_score < 50:
#         return 0, 0.90  # At Risk
#     elif avg_score < 80:
#         return 1, 0.95  # Average
#     else:
#         return 2, 0.98  # Good



# import pandas as pd
# import joblib
# import os

# # Load model once
# MODEL_PATH = os.path.join("models", "student_classifier.pkl")
# COLS_PATH = os.path.join("models", "expected_columns.txt")

# model = joblib.load(MODEL_PATH)

# # Load expected columns
# with open(COLS_PATH, "r") as f:
#     expected_columns = [line.strip() for line in f.readlines()]

# # Map label index to class name
# label_map = {0: "At Risk", 1: "Average", 2: "Good"}

# def predict_performance(input_dict):
#     """
#     Accepts input as dictionary (1 row), applies encoding, aligns features,
#     runs prediction and returns label + confidence
#     """

#     # Convert input to DataFrame
#     df_input = pd.DataFrame(input_dict)

#     # Apply one-hot encoding
#     df_encoded = pd.get_dummies(df_input)

#     # Ensure all expected columns are present
#     for col in expected_columns:
#         if col not in df_encoded:
#             df_encoded[col] = 0

#     # Ensure correct order
#     df_encoded = df_encoded[expected_columns]

#     # Run prediction
#     pred = model.predict(df_encoded)[0]
#     prob = max(model.predict_proba(df_encoded)[0])

#     return pred, prob






import os
import pandas as pd
import joblib

# Get absolute base path of the current file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "..", "models", "student_classifier.pkl")
COLS_PATH = os.path.join(BASE_DIR, "..", "..", "models", "expected_columns.txt")

# Load the model
model = joblib.load(MODEL_PATH)

# Load expected columns
with open(COLS_PATH, "r") as f:
    expected_columns = [line.strip() for line in f.readlines()]

label_map = {0: "At Risk", 1: "Average", 2: "Good"}

def predict_performance(input_dict):
    df_input = pd.DataFrame(input_dict)
    df_encoded = pd.get_dummies(df_input)

    for col in expected_columns:
        if col not in df_encoded:
            df_encoded[col] = 0

    df_encoded = df_encoded[expected_columns]
    pred = model.predict(df_encoded)[0]
    prob = max(model.predict_proba(df_encoded)[0])
    return pred, prob
