# train_model.py

import json
import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)

# ==========================================
# Load Dataset
# ==========================================

df = pd.read_csv("Training.csv")

# Remove unwanted column if present
df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

# ==========================================
# Prepare Features and Target
# ==========================================

X = df.drop("prognosis", axis=1)
y = df["prognosis"]

# Save symptom names
joblib.dump(list(X.columns), "models/symptoms.pkl")

# Encode disease names
label_encoder = LabelEncoder()
y = label_encoder.fit_transform(y)

# Save encoder
joblib.dump(label_encoder, "models/label_encoder.pkl")

# ==========================================
# Split Dataset
# ==========================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# ==========================================
# Define Models
# ==========================================

models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "KNN": KNeighborsClassifier(n_neighbors=5),
    "Decision Tree": DecisionTreeClassifier(random_state=42)
}

metrics = {}

best_model = None
best_accuracy = 0
best_model_name = ""

# ==========================================
# Train Models
# ==========================================

for model_name, model in models.items():

    # Train
    model.fit(X_train, y_train)

    # Predict
    predictions = model.predict(X_test)

    # Evaluation
    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions, average="weighted")
    recall = recall_score(y_test, predictions, average="weighted")
    f1 = f1_score(y_test, predictions, average="weighted")

    # Store metrics
    metrics[model_name] = {
        "Accuracy": round(accuracy, 4),
        "Precision": round(precision, 4),
        "Recall": round(recall, 4),
        "F1 Score": round(f1, 4)
    }

    # Save each trained model
    filename = model_name.lower().replace(" ", "_") + ".pkl"
    joblib.dump(model, f"models/{filename}")

    # Check best model
    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_model = model
        best_model_name = model_name

# ==========================================
# Save Best Model
# ==========================================

joblib.dump(best_model, "models/best_model.pkl")

# ==========================================
# Save Metrics
# ==========================================

with open("models/metrics.json", "w") as file:
    json.dump(metrics, file, indent=4)

# ==========================================
# Display Results
# ==========================================

print("\nModel Performance\n")

for model_name, values in metrics.items():

    print(f"{model_name}")
    print(f"Accuracy : {values['Accuracy']}")
    print(f"Precision: {values['Precision']}")
    print(f"Recall   : {values['Recall']}")
    print(f"F1 Score : {values['F1 Score']}")
    print("-" * 35)

print(f"\nBest Model : {best_model_name}")
print(f"Accuracy   : {best_accuracy:.4f}")

print("\nAll models saved successfully!")