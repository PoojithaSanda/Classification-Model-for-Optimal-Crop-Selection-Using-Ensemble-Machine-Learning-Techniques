import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, MinMaxScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib
import os

 # Load dataset
data = pd.read_csv("dataset/Crop_recommendation.csv")

 # Split features and target
X = data.drop('label', axis=1)
y = data['label']

 # Encode target labels
le = LabelEncoder()
y_encoded = le.fit_transform(y)
 # Scale features
scaler = MinMaxScaler()
X_scaled = scaler.fit_transform(X)

 # Train-test split
X_train, X_test, y_train, y_test = train_test_split(
     X_scaled, y_encoded, test_size=0.2, random_state=42
 )

 # Train Random Forest
model = RandomForestClassifier(n_estimators=200, random_state=42)
model.fit(X_train, y_train)

 # Evaluate
accuracy = accuracy_score(y_test, model.predict(X_test))
print("Model Accuracy:", accuracy * 100)

 # Save model
os.makedirs("model", exist_ok=True)
joblib.dump(model, "model/crop_model.pkl")
joblib.dump(le, "model/label_encoder.pkl")
joblib.dump(scaler, "model/scaler.pkl")

print("Model saved successfully")