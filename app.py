from flask import Flask, render_template, request, redirect, url_for, session
import numpy as np
import joblib
import json

app = Flask(__name__)
app.secret_key = "crop_secret_key"

# Load trained model
model = joblib.load("model/crop_model.pkl")
label_encoder = joblib.load("model/label_encoder.pkl")
scaler = joblib.load("model/scaler.pkl")


# ---------------- LOGIN ----------------
@app.route('/', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        if username == "admin" and password == "admin":

            session['user'] = username
            return redirect(url_for('home'))

        else:
            return render_template('login.html', error="Invalid credentials")

    return render_template('login.html')


# ---------------- HOME ----------------
@app.route('/home')
def home():

    if 'user' not in session:
        return redirect(url_for('login'))

    return render_template('home.html')


# ---------------- RECOMMEND PAGE ----------------
@app.route('/recommend')
def recommend():

    if 'user' not in session:
        return redirect(url_for('login'))

    return render_template('recommend.html')


# ---------------- PREDICT ----------------
@app.route('/predict', methods=['POST'])
def predict():

    if 'user' not in session:
        return redirect(url_for('login'))

    try:

        N = float(request.form['N'])
        P = float(request.form['P'])
        K = float(request.form['K'])
        temperature = float(request.form['temperature'])
        humidity = float(request.form['humidity'])
        ph = float(request.form['ph'])
        rainfall = float(request.form['rainfall'])

        values = [N, P, K, temperature, humidity, ph, rainfall]

        # -------- VALIDATION CHECK --------
        if all(v == 0 for v in values):
            return render_template(
                "recommend.html",
                error="All input values cannot be zero. Please enter valid soil and climate data."
            )

        # -------- MODEL PREDICTION --------
        input_data = np.array(values).reshape(1, -1)

        input_scaled = scaler.transform(input_data)

        prediction = model.predict(input_scaled)

        crop_name = label_encoder.inverse_transform(prediction)[0]

        graph_values = json.dumps(values)

        return render_template(
            'result.html',
            crop=crop_name,
            values=graph_values
        )

    except Exception as e:
        return f"Error occurred: {str(e)}"


# ---------------- ABOUT ----------------
@app.route('/about')
def about():
    return render_template('about.html')


# ---------------- LOGOUT ----------------
@app.route('/logout')
def logout():

    session.pop('user', None)

    return redirect(url_for('login'))


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)