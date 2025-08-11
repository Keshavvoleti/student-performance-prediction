# Preprocessing: one-hot encoding, graph matrix, etc.
import pandas as pd
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline


def load_and_preprocess_data(file_path):
    """
    Loads and preprocesses student data.

    Returns:
        features (pd.DataFrame): Processed input features
        labels (pd.Series): Target performance labels
    """
    df = pd.read_csv(file_path)

    # Drop missing if any
    df.dropna(inplace=True)

    # Separate features and target
    X = df.drop(columns=['performance'])
    y = df['performance']

    # Identify categorical and numeric features
    categorical_cols = X.select_dtypes(include=['object']).columns.tolist()
    numeric_cols = X.select_dtypes(include=['int64', 'float64']).columns.tolist()

    # Build preprocessing pipeline
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', StandardScaler(), numeric_cols),
            ('cat', OneHotEncoder(drop='first', sparse=False), categorical_cols)
        ]
    )

    X_processed = preprocessor.fit_transform(X)
    feature_names = numeric_cols + preprocessor.named_transformers_['cat'].get_feature_names_out(categorical_cols).tolist()
    X_df = pd.DataFrame(X_processed, columns=feature_names)

    return X_df, y
