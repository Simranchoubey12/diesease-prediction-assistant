# utils/preprocessing.py

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder


def load_data(filepath):
    """Load dataset."""
    df = pd.read_csv(filepath)

    # Remove unnamed columns if present
    df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

    return df


def prepare_data(df):
    """Separate features and target."""

    X = df.drop("prognosis", axis=1)
    y = df["prognosis"]

    return X, y


def encode_target(y):
    """Encode disease labels."""

    encoder = LabelEncoder()
    y_encoded = encoder.fit_transform(y)

    return y_encoded, encoder


def split_dataset(X, y):
    """Split dataset into train and test."""

    return train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )
