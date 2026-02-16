import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score


# ==========================
# 1. LOAD DATASET
# ==========================
# Replace "transactions.csv" with your file name
df = pd.read_csv("transactions.csv")

print("Dataset Loaded Successfully!")
print(df.head())


# ==========================
# 2. BASIC CLEANING
# ==========================
# Fill missing values
df.fillna(method="ffill", inplace=True)

# If Time column exists like "HH:MM:SS" or "YYYY-MM-DD HH:MM:SS"
# Convert time into Hour (0-23)
if "Time" in df.columns:
    try:
        df["Time"] = pd.to_datetime(df["Time"])
        df["Hour"] = df["Time"].dt.hour
    except:
        # If already numeric time then skip
        df["Hour"] = 12


# ==========================
# 3. RULE BASED FRAUD SCORE
# ==========================
df["fraud_score"] = 0

# Rule 1: High Amount
if "Amount" in df.columns:
    df.loc[df["Amount"] > 50000, "fraud_score"] += 3

# Rule 2: Online + High Amount
if "Mode" in df.columns and "Amount" in df.columns:
    df.loc[(df["Mode"].str.lower() == "online") & (df["Amount"] > 20000), "fraud_score"] += 2

# Rule 3: Multiple Failed Attempts
if "FailedAttempts" in df.columns:
    df.loc[df["FailedAttempts"] >= 3, "fraud_score"] += 2

# Rule 4: Night Transactions (12AM - 4AM) + High Amount
if "Hour" in df.columns and "Amount" in df.columns:
    df.loc[((df["Hour"] >= 0) & (df["Hour"] <= 4)) & (df["Amount"] > 15000), "fraud_score"] += 1

# Rule 5: Risky Merchant Category
risky_merchants = ["gambling", "crypto", "unknown", "casino"]
if "MerchantCategory" in df.columns:
    df.loc[df["MerchantCategory"].str.lower().isin(risky_merchants), "fraud_score"] += 2

# Rule 6: International Transaction + High Amount
if "Country" in df.columns and "HomeCountry" in df.columns and "Amount" in df.columns:
    df.loc[(df["Country"] != df["HomeCountry"]) & (df["Amount"] > 10000), "fraud_score"] += 3


# ==========================
# 4. FINAL FRAUD LABEL
# ==========================
# Fraud if fraud_score >= 5
df["Fraud"] = (df["fraud_score"] >= 5).astype(int)

print("\nFraud Label Distribution:")
print(df["Fraud"].value_counts())


# ==========================
# 5. PREPARE DATA FOR MODEL
# ==========================
# Drop unnecessary columns
drop_cols = []
for col in ["Fraud", "fraud_score", "Time", "TransactionID"]:
    if col in df.columns:
        drop_cols.append(col)

X = df.drop(columns=drop_cols)
y = df["Fraud"]

# Convert categorical columns to numeric using OneHotEncoding
X = pd.get_dummies(X, drop_first=True)

print("\nFinal Features Shape:", X.shape)


# ==========================
# 6. TRAIN TEST SPLIT
# ==========================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)


# ==========================
# 7. TRAIN MODEL
# ==========================
model = RandomForestClassifier(n_estimators=150, random_state=42)
model.fit(X_train, y_train)


# ==========================
# 8. EVALUATE MODEL
# ==========================
y_pred = model.predict(X_test)

print("\n✅ Model Evaluation:")
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))


# ==========================
# 9. PREDICT NEW TRANSACTION
# ==========================
# Example: create a new transaction dictionary
# NOTE: You must give values according to your dataset columns
new_data = {
    "Amount": 60000,
    "Mode": "Online",
    "FailedAttempts": 1,
    "MerchantCategory": "crypto",
    "Country": "USA",
    "HomeCountry": "India",
    "Hour": 2
}

# Convert to DataFrame
new_df = pd.DataFrame([new_data])

# One-hot encode like training data
new_df = pd.get_dummies(new_df, drop_first=True)

# Align columns with training dataset
new_df = new_df.reindex(columns=X.columns, fill_value=0)

# Predict
prediction = model.predict(new_df)[0]

print("\n🔍 New Transaction Prediction:", "FRAUD 🚨" if prediction == 1 else "NOT FRAUD ✅")
