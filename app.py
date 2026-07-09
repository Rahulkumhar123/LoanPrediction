from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

model = joblib.load("loan_model.pkl")
encoders = joblib.load("label_encoders.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    data = {}

    data["loan_amount"] = float(request.form["loan_amount"])
    data["income"] = float(request.form["income"])
    data["Credit_Score"] = int(request.form["Credit_Score"])
    data["property_value"] = float(request.form["property_value"])
    data["LTV"] = float(request.form["LTV"])
    data["rate_of_interest"] = float(request.form["rate_of_interest"])
    data["term"] = int(request.form["term"])

    categorical = [
        "loan_type",
        "loan_purpose",
        "Credit_Worthiness",
        "credit_type",
        "age",
        "Gender",
        "Region",
        "occupancy_type"
    ]

    for col in categorical:
        value = request.form[col]
        data[col] = encoders[col].transform([value])[0]

    df = pd.DataFrame([data])

    prediction = model.predict(df)[0]

    result = encoders["Status"].inverse_transform([prediction])[0]
    if result == 1 or str(result) == "1":
        result = "✅ Loan Approved"
    else:
        result = "❌ Loan Rejected"

    return render_template("index.html", prediction=result)


if __name__ == "__main__":
    app.run(debug=True)