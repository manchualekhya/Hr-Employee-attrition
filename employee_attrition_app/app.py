from flask import Flask, render_template, request
import pickle
import numpy as np

# Load model
model = pickle.load(open("employee_attrition_model.pkl", "rb"))

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        age = int(request.form["Age"])
        income = int(request.form["MonthlyIncome"])
        distance = int(request.form["DistanceFromHome"])
        job_role = request.form["JobRole"]
        overtime = request.form["OverTime"]

        job_map = {"Sales Executive": 0, "Research Scientist": 1, "Manager": 2, "Laboratory Technician": 3}
        overtime_map = {"Yes": 1, "No": 0}

        features = np.array([[age, income, distance, job_map[job_role], overtime_map[overtime]]])

        prediction = model.predict(features)[0]
        prob = model.predict_proba(features)[0][1] * 100

        result = "Likely to LEAVE" if prediction == 1 else "Likely to STAY"

        return render_template("index.html", prediction=result, probability=round(prob, 2))
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    app.run(debug=True)
