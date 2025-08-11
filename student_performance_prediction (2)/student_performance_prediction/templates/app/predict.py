from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import pandas as pd
from sklearn.preprocessing import LabelEncoder

def train_and_predict(df):
    label_encoders = {}
    for column in ['ParentQualification', 'SocioEconomicStatus', 'PerformanceCategory']:
        le = LabelEncoder()
        df[column] = le.fit_transform(df[column])
        label_encoders[column] = le

    X = df[['Age', 'Gender', 'StudyTime', 'Attendance', 'ExamScores', 'ParentQualification', 'SocioEconomicStatus']]
    y = df['PerformanceCategory']
    
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    return model, label_encoders


# from sklearn.ensemble import RandomForestClassifier
# from sklearn.metrics import accuracy_score
# import pandas as pd
# from sklearn.preprocessing import LabelEncoder

# def train_and_predict(df):
#     label_encoders = {}
    
#     # Encode categorical columns
#     for column in ['Gender', 'ParentQualification', 'SocioEconomicStatus', 'PerformanceCategory']:
#         le = LabelEncoder()
#         df[column] = le.fit_transform(df[column])
#         label_encoders[column] = le

#     # Define features and target
#     feature_cols = ['Age', 'Gender', 'StudyTime', 'Attendance', 'ExamScores', 'ParentQualification', 'SocioEconomicStatus']
#     X = df[feature_cols]
#     y = df['PerformanceCategory']
    
#     # Train Random Forest model
#     model = RandomForestClassifier(n_estimators=100, random_state=42)
#     model.fit(X, y)

#     return model, label_encoders, feature_cols
