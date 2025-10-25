import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import joblib

# --- Configuration ---
csv_path = r"F:\Ostad\fastapi-heart\Heart.csv"  # path to your CSV
target_col = "target"  # update this if your CSV uses a different target column name
model_dir = "model"
model_path = os.path.join(model_dir, "heart_model.joblib")

# --- Step 1: Check if CSV exists ---
if not os.path.exists(csv_path):
    print(f"❌ CSV file not found at: {csv_path}")
    exit()

# --- Step 2: Load dataset ---
df = pd.read_csv(csv_path)
print(" CSV loaded successfully!")
print("Columns in CSV:", list(df.columns))

# --- Step 3: Check if target column exists ---
if target_col not in df.columns:
    print(f"Column '{target_col}' not found in CSV. Available columns: {list(df.columns)}")
    exit()

# --- Step 4: Split features and target ---
X = df.drop(target_col, axis=1)
y = df[target_col]



# --- Step 5: Split dataset into train and test ---
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# --- Step 6: Train model ---
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)
print(" Model trained successfully!")

# --- Step 7: Create model folder if it doesn't exist ---
os.makedirs(model_dir, exist_ok=True)

# --- Step 8: Save model ---
joblib.dump(model, model_path)
print(f" Model saved successfully at '{model_path}'!")
