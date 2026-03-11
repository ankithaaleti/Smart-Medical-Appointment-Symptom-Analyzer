from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
import pandas as pd
import joblib
import os

# Get the path to your files
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# --- LOAD ASSETS ONCE ---
model = joblib.load(os.path.join(BASE_DIR, "disease_model.pkl"))
symptom_columns = joblib.load(os.path.join(BASE_DIR, "symptom_columns.pkl"))
doctor_data = pd.read_csv(os.path.join(BASE_DIR, "Doctor_Versus_Disease.csv"), encoding="latin1")
doctor_data.columns = ["disease", "doctor"]
disease_doctor_map = dict(zip(doctor_data["disease"].str.strip(), doctor_data["doctor"]))

@api_view(['POST'])
def predict_disease(request):
    # Get symptoms list from React request
    user_symptoms = request.data.get('symptoms', [])
    user_symptoms = [s.strip().lower() for s in user_symptoms]

    # Create input vector
    input_data = [0] * len(symptom_columns)
    for symptom in user_symptoms:
        if symptom in symptom_columns:
            idx = symptom_columns.index(symptom)
            input_data[idx] = 1

    input_df = pd.DataFrame([input_data], columns=symptom_columns)

    # Predict
    predicted_disease = model.predict(input_df)[0]
    doctor = disease_doctor_map.get(predicted_disease.strip(), "General Physician")

    return Response({
        "predicted_disease": predicted_disease,
        "recommended_doctor": doctor
    })

# Create your views here.
