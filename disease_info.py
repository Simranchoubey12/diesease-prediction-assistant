import json

with open("disease_data.json", "r") as file:
    disease_data = json.load(file)


def get_disease_info(disease):
    return disease_data.get(
        disease,
        {
            "description": "Information not available.",
            "causes": "Not available.",
            "common_symptoms": [],
            "precautions": [],
            "diet": [],
            "recovery_tips": [],
            "recommended_specialist": "General Physician",
            "general_medicines": []
        }
    )