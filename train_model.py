'''import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib
doctor_data = pd.read_csv("Doctor_Versus_Disease.csv",encoding="latin1")
doctor_data.columns = ["disease","doctor"]
disease_doctor_map = dict(
    zip(doctor_data["disease"], doctor_data["doctor"])
)
# Load symptom-disease dataset
data = pd.read_csv("DiseaseAndSymptoms.csv",encoding="latin1")
data=data.drop_duplicates()
data.fillna(0, inplace=True)
# Convert symptoms to numeric
for col in data.columns:
    if col != "disease":
        data[col] = data[col].apply(lambda x: 1 if x != 0 else 0)
# Features (symptoms)
X =data.drop('Disease',axis=1)
# Target (disease)
y = data["Disease"]
# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)
# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)
# Save trained model
joblib.dump(model, "disease_model.pkl")
joblib.dump(X.columns, "symptom_columns.pkl")
print("Model trained and saved successfully")'''
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# 1. Load data
data = pd.read_csv("DiseaseAndSymptoms.csv", encoding="latin1")

# 2. Clean the data
# Strip whitespace and lowercase everything so " Fever" and "fever" are the same
symptom_cols = [c for c in data.columns if c != 'Disease']
for col in symptom_cols:
    data[col] = data[col].astype(str).str.strip().str.lower()

# 3. Create One-Hot Encoding
# pd.get_dummies creates columns for every unique symptom found
X = pd.get_dummies(data[symptom_cols], prefix='', prefix_sep='')

# 4. Merge duplicate columns
# If 'fever' appeared in Symptom_1 and Symptom_2, we now have two 'fever' columns.
# This line merges them into one 'fever' column.
# Transpose, group by the index (symptom names), take the max, and transpose back
X = X.T.groupby(level=0).max().T
# 5. Drop the "noise" columns (empty values that became columns)
for trash in ['nan', '0', 'none', '']:
    if trash in X.columns:
        X = X.drop(trash, axis=1)

# 6. Target variable
y = data['Disease'].str.strip()

# 7. Train the model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# 8. Save
joblib.dump(model, "disease_model.pkl")
joblib.dump(list(X.columns), "symptom_columns.pkl")

print(f"Model trained successfully! Recognized {len(X.columns)} unique symptoms.")
