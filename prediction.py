# utils/prediction.py

import joblib

from utils.config import (
    BEST_MODEL_PATH,
    SYMPTOMS_PATH,
    LABEL_ENCODER_PATH
)

# Load files
model = joblib.load(BEST_MODEL_PATH)
symptom_list = joblib.load(SYMPTOMS_PATH)
label_encoder = joblib.load(LABEL_ENCODER_PATH)


def create_input_vector(selected_symptoms):
    """
    Convert selected symptoms into model input.
    """

    vector = []

    for symptom in symptom_list:
        if symptom in selected_symptoms:
            vector.append(1)
        else:
            vector.append(0)

    return vector


def predict_disease(selected_symptoms):
    """
    Predict disease from selected symptoms.
    """

    input_vector = create_input_vector(selected_symptoms)

    prediction = model.predict([input_vector])[0]

    disease = label_encoder.inverse_transform([prediction])[0]

    confidence = None

    if hasattr(model, "predict_proba"):
        confidence = max(model.predict_proba([input_vector])[0])

    return disease, confidence