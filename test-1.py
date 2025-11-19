import os

# Define project structure
structure = {
    "employee_attrition_app": {
        "app.py": """from flask import Flask, render_template, request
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
""",

        "train_model.py": """import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder

# Load dataset
df = pd.read_csv("data/employee_attrition.csv")

# Example preprocessing (simplified)
le = LabelEncoder()
df['OverTime'] = le.fit_transform(df['OverTime'])
df['JobRole'] = le.fit_transform(df['JobRole'])

X = df[['Age', 'MonthlyIncome', 'DistanceFromHome', 'JobRole', 'OverTime']]
y = df['Attrition'].map({'Yes': 1, 'No': 0})

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Save model
pickle.dump(model, open("employee_attrition_model.pkl", "wb"))

print("Model trained and saved as employee_attrition_model.pkl")
""",

        "requirements.txt": """flask
scikit-learn
pandas
numpy
""",

        "templates": {
            "index.html": """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Employee Attrition Predictor</title>
  <link rel="stylesheet" href="/static/style.css">
</head>
<body>
  <h1>👩‍💼 Employee Attrition Prediction</h1>
  <form action="/predict" method="POST">
    <label>Age:</label>
    <input type="number" name="Age" required>

    <label>Monthly Income:</label>
    <input type="number" name="MonthlyIncome" required>

    <label>Distance From Home:</label>
    <input type="number" name="DistanceFromHome" required>

    <label>Job Role:</label>
    <select name="JobRole">
      <option value="Sales Executive">Sales Executive</option>
      <option value="Research Scientist">Research Scientist</option>
      <option value="Manager">Manager</option>
      <option value="Laboratory Technician">Laboratory Technician</option>
    </select>

    <label>Over Time:</label>
    <select name="OverTime">
      <option value="Yes">Yes</option>
      <option value="No">No</option>
    </select>

    <button type="submit">Predict</button>
  </form>

  {% if prediction %}
  <div>
    <h2>Result: {{ prediction }}</h2>
    <p>Probability of leaving: {{ probability }}%</p>
  </div>
  {% endif %}
</body>
</html>
"""
        },

        "static": {
            "style.css": """body {
  font-family: Arial, sans-serif;
  background: #eef7f2;
  padding: 20px;
  text-align: center;
}
form {
  background: #fff;
  padding: 20px;
  display: inline-block;
  border-radius: 8px;
  box-shadow: 0 2px 6px rgba(0,0,0,0.1);
}
label {
  display: block;
  margin-top: 10px;
  font-weight: bold;
}
input, select, button {
  margin-top: 5px;
  margin-bottom: 15px;
  padding: 8px;
  width: 100%;
}
button {
  background: #27ae60;
  color: white;
  border: none;
  border-radius: 5px;
  cursor: pointer;
  font-size: 1rem;
}
button:hover {
  background: #145a32;
}
"""
        },

        "data": {
            "employee_attrition.csv": "Attrition,Age,MonthlyIncome,DistanceFromHome,JobRole,OverTime\nYes,34,5000,5,Sales Executive,Yes\nNo,28,3000,2,Research Scientist,No\nNo,45,8000,10,Manager,No\nYes,29,3500,3,Laboratory Technician,Yes"
        }
    }
}

# Function to create structure
def create_structure(base, struct):
    for name, content in struct.items():
        path = os.path.join(base, name)
        if isinstance(content, dict):
            os.makedirs(path, exist_ok=True)
            create_structure(path, content)
        else:
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)

# Run
create_structure(".", structure)
print("✅ Project 'employee_attrition_app' created with all files.")
