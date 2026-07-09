import mysql.connector
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report, confusion_matrix

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=os.getenv("MYSQL_PASSWORD"),   # Replace with your actual password
    database="LoanPrediction"
)

cursor = conn.cursor()

cursor.execute("SELECT * FROM loan_data")

rows = cursor.fetchall()

columns = [col[0] for col in cursor.description]

df = pd.DataFrame(rows, columns=columns)

cursor.close()

print(df.head())      # Display first 5 rows
print(df.shape)       # Display (rows, columns)

conn.close()
print(df.isnull().sum())
print(df.isnull().sum())

# Fill missing values if any
df.fillna(df.mode().iloc[0], inplace=True)

# Remove ID
df.drop("ID", axis=1, inplace=True)

# Encode categorical columns
from sklearn.preprocessing import LabelEncoder
import joblib

encoders = {}

for col in df.select_dtypes(include="object").columns:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le


X = df.drop("Status", axis=1)   # Replace Status if needed
y = df["Status"]

print(X.columns.tolist())

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier(
    n_estimators=100,
random_state=42
)

model.fit(X_train, y_train)
y_pred = model.predict(X_test)


accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)


print(confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred))


joblib.dump(model, "loan_model.pkl")
joblib.dump(encoders, "label_encoders.pkl")

print("Model and encoders saved successfully!")