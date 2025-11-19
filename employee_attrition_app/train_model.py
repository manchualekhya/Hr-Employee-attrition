import pandas as pd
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
