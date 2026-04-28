import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score

# Load the Kaggle dataset
df = pd.read_csv('housing_data.csv')

# 1. Handle Missing Values
# Fill numerical gaps with the median to avoid outliers skewing results
df = df.fillna(df.median(numeric_only=True))

# 2. Encode Categorical Variables
# Linear regression needs numbers, so we convert "Location" or "Zoning" into integers
le = LabelEncoder()
categorical_cols = df.select_dtypes(include=['object']).columns
for col in categorical_cols:
    df[col] = le.fit_transform(df[col].astype(str))

# 3. Feature Selection
# X = Features (Size, Rooms, Location), y = Target (Price)
X = df.drop('SalePrice', axis=1)
y = df['SalePrice']

# 4. Split and Scale
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Initialize and Train
model = LinearRegression()
model.fit(X_train, y_train)

# Make Predictions
predictions = model.predict(X_test)

# Evaluate Performance
print(f"R-squared Score: {r2_score(y_test, predictions):.4f}")
print(f"Mean Absolute Error: ${mean_absolute_error(y_test, predictions):,.2f}")