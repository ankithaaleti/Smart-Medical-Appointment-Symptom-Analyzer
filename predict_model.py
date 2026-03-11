'''import pandas as pd
import joblib
from sklearn.preprocessing import LabelEncoder
model = joblib.load("disease_model.pkl")
doctor_data = pd.read_csv("Doctor_Versus_Disease.csv", encoding="latin1")
doctor_data.columns = ["disease","doctor"]
disease_doctor_map = dict(zip(doctor_data["disease"], doctor_data["doctor"]))
data = pd.read_csv("DiseaseAndSymptoms.csv", encoding="latin1")
symptom_columns = joblib.load("symptom_columns.pkl")
le = LabelEncoder()
le.fit(data["Disease"])
user_symptoms = [s.strip() for s in input("Enter symptoms: ").split(",")]
input_data = [0]*len(symptom_columns)
for symptom in user_symptoms:
    if symptom in symptom_columns:
        index = list(symptom_columns).index(symptom)
        input_data[index] = 1
input_df = pd.DataFrame([input_data], columns=symptom_columns)
prediction = model.predict(input_df)
predicted_disease =le.inverse_transform(prediction)[0]
doctor = disease_doctor_map.get(predicted_disease,"General Physician")
print("Predicted Disease:",predicted_disease)
print("Recommended Doctor:",doctor)'''
import pandas as pd
import joblib
model = joblib.load("disease_model.pkl")
symptom_columns = joblib.load("symptom_columns.pkl")
doctor_data = pd.read_csv("Doctor_Versus_Disease.csv", encoding="latin1")
doctor_data.columns = ["disease","doctor"]
disease_doctor_map = dict(zip(doctor_data["disease"].str.strip(), doctor_data["doctor"]))
# Get user input
user_input = input("Enter symptoms (comma separated): ").lower()
user_symptoms = [s.strip() for s in user_input.split(",")]
# Create input vector
input_data = [0] * len(symptom_columns)
for symptom in user_symptoms:
    if symptom in symptom_columns:
        idx = symptom_columns.index(symptom)
        input_data[idx] = 1
#else:
 #   print(f"Warning: Symptom '{symptom}' not recognized.")
input_df = pd.DataFrame([input_data], columns=symptom_columns)
# Predict (RandomForest returns the string label directly if trained on strings)
predicted_disease = model.predict(input_df)[0]
doctor = disease_doctor_map.get(predicted_disease.strip(), "General Physician")
#print("-" * 30)
print(f"Predicted Disease: {predicted_disease}")
print(f"Recommended Doctor: {doctor}")
