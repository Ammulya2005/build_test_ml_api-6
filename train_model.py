from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

iris = load_iris()

X = iris.data
y = iris.target

model = RandomForestClassifier()

model.fit(X, y)

os.makedirs("app/saved_model", exist_ok=True)

joblib.dump(model, "app/saved_model/model.pkl")

print("Model Saved Successfully")