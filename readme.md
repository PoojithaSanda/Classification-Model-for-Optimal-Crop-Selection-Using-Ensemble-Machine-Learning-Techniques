# 🌾 Crop_Recommendation_using_Classification_and_Ensemble_Techniques

## 🌱 Crop Recommendation System (Major Project)

An intelligent **Crop Recommendation System** developed as a major academic project using Machine Learning and Ensemble Techniques.  
This system predicts the most suitable crop based on soil nutrients and environmental conditions, helping farmers make data-driven decisions.

---

## 📌 Project Motivation

Agriculture productivity depends heavily on selecting the right crop based on soil and climate conditions.  
Traditional methods rely on experience and may lead to poor yield.

This project solves that by combining:

- 🌾 Machine Learning predictions  
- 📊 Data-driven agricultural insights  

---

## 🎯 Objectives

- To build an accurate crop recommendation model  
- To use classification algorithms for prediction  
- To improve performance using ensemble techniques  
- To provide a simple and user-friendly web interface  

---

## 🚀 Key Features

- ✅ Prediction based on:
  - Nitrogen (N)
  - Phosphorus (P)
  - Potassium (K)
  - Temperature
  - Humidity
  - pH
  - Rainfall  

- ✅ Machine Learning Models Used:
  - Decision Tree  
  - Random Forest  
  - (Optional: SVM / Logistic Regression if used)

- ✅ Ensemble Learning for better accuracy  

- ✅ Data preprocessing:
  - Handling missing values  
  - Feature scaling using StandardScaler  

- ✅ Real-time prediction through Flask web app  

- ✅ Clean UI with result display  

---

## 🧠 System Architecture & Workflow

1. Data Collection (Crop dataset)  
2. Data Preprocessing (cleaning, scaling)  
3. Feature Selection  
4. Train–Test Split  
5. Model Training (classification + ensemble)  
6. Model Evaluation  
7. Deployment using Flask  
8. User input → Prediction → Result display  

---

## 🛠️ Tech Stack

- **Programming Language:** Python  
- **Machine Learning:** Scikit-learn  
- **Data Processing:** Pandas, NumPy  
- **Visualization:** Matplotlib (optional)  
- **Web Framework:** Flask  
- **Model Storage:** Joblib / Pickle  
- **Frontend:** HTML, CSS, Bootstrap  
- **Version Control:** Git & GitHub  

---

## 📂 Project Structure
CropRecommendationSystem/
│
├── app.py
├── train_model.py
├── requirements.txt
│
├── dataset/
│ └── Crop_recommendation.csv
│
├── model/
│ ├── crop_model.pkl
│ ├── scaler.pkl
│ └── label_encoder.pkl
│
├── static/
│ ├── css/
│ ├── js/
│ └── images/
│
├── templates/
│ ├── home.html
│ ├── login.html
│ ├── croprecommendation.html
│ ├── result.html
│ └── about.html


---

## ▶️ How to Run the Project

```bash
# Create virtual environment
python -m venv venv

# Activate
venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt

# Train model (optional)
python train_model.py

# Run application
python app.py


Open in browser:

http://127.0.0.1:5000/

📊 Model Performance
High accuracy on crop dataset
Good classification performance across crops
Improved results using ensemble techniques
🖼️ Sample Outputs
🟢 Suitable Crop Prediction

Input Parameters

Nitrogen: 90
Phosphorus: 42
Potassium: 43
Temperature: 20.8°C
Humidity: 82%
pH: 6.5
Rainfall: 202 mm

Model Output

🌾 Recommended Crop: Rice

🟡 Another Prediction Example

Input Parameters

Nitrogen: 50
Phosphorus: 30
Potassium: 25
Temperature: 28°C
Humidity: 65%
pH: 7.0
Rainfall: 120 mm

Model Output

🌾 Recommended Crop: Maize

🚀 Future Improvements
🌦️ Integrate real-time weather API
📱 Mobile-friendly UI
☁️ Cloud deployment (AWS / Render)
📊 Add crop yield prediction
🤖 Improve model using advanced ensemble techniques
