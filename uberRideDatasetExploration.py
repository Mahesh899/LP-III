import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
import warnings
import kagglehub
import os

warnings.filterwarnings('ignore')

# Download dataset from KaggleHub
path = kagglehub.dataset_download("yasserh/uber-fares-dataset")
print("Path to dataset files:", path)

# Load CSV file from downloaded path
csv_path = os.path.join(path, "uber.csv")
df = pd.read_csv(csv_path)

print("Dataset Loaded Successfully.")
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())


df.drop_duplicates(inplace=True)
df.dropna(inplace=True)
df = df[df['fare_amount'] > 0]
df = df[
    (df['pickup_longitude'].between(-180, 180)) &
    (df['dropoff_longitude'].between(-180, 180)) &
    (df['pickup_latitude'].between(-90, 90)) &
    (df['dropoff_latitude'].between(-90, 90))
]

df['pickup_datetime'] = pd.to_datetime(df['pickup_datetime'], errors='coerce')
df = df[df['pickup_datetime'].notna()]
df['hour'] = df['pickup_datetime'].dt.hour
df['day'] = df['pickup_datetime'].dt.day
df['month'] = df['pickup_datetime'].dt.month
df['year'] = df['pickup_datetime'].dt.year
df['day_of_week'] = df['pickup_datetime'].dt.dayofweek

def haversine(lat1, lon1, lat2, lon2):
    lat1, lon1, lat2, lon2 = map(np.radians, [lat1, lon1, lat2, lon2])
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = np.sin(dlat / 2)**2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2)**2
    c = 2 * np.arcsin(np.sqrt(a))
    R = 6371
    return R * c

df['distance_km'] = haversine(
    df['pickup_latitude'], df['pickup_longitude'],
    df['dropoff_latitude'], df['dropoff_longitude']
)
df = df[(df['distance_km'] > 0.1) & (df['distance_km'] < 100)]

Q1 = df['fare_amount'].quantile(0.25)
Q3 = df['fare_amount'].quantile(0.75)
IQR = Q3 - Q1
upper_limit = Q3 + 1.5 * IQR
lower_limit = Q1 - 1.5 * IQR
df = df[(df['fare_amount'] >= lower_limit) & (df['fare_amount'] <= upper_limit)]

print("Dataset after cleaning:", df.shape)

corr = df[['fare_amount', 'distance_km', 'passenger_count', 'hour', 'day', 'month']].corr()
print("\nCorrelation with fare_amount:")
print(corr['fare_amount'].sort_values(ascending=False))

features = ['distance_km', 'passenger_count', 'hour', 'day_of_week', 'month', 'year']
X = df[features]
y = df['fare_amount']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

lr = LinearRegression()
lr.fit(X_train_scaled, y_train)
y_pred_lr = lr.predict(X_test_scaled)

lr_r2 = r2_score(y_test, y_pred_lr)
lr_rmse = mean_squared_error(y_test, y_pred_lr) ** 0.5
lr_mae = mean_absolute_error(y_test, y_pred_lr)

print("\nLinear Regression Performance:")
print(f"R² Score: {lr_r2:.3f}")
print(f"RMSE: {lr_rmse:.3f}")
print(f"MAE: {lr_mae:.3f}")

rf = RandomForestRegressor(n_estimators=200, random_state=42)
rf.fit(X_train, y_train)
y_pred_rf = rf.predict(X_test)

rf_r2 = r2_score(y_test, y_pred_rf)
rf_rmse = mean_squared_error(y_test, y_pred_rf) ** 0.5
rf_mae = mean_absolute_error(y_test, y_pred_rf)

print("\nRandom Forest Regression Performance:")
print(f"R² Score: {rf_r2:.3f}")
print(f"RMSE: {rf_rmse:.3f}")
print(f"MAE: {rf_mae:.3f}")

comparison = pd.DataFrame({
    'Model': ['Linear Regression', 'Random Forest'],
    'R2 Score': [lr_r2, rf_r2],
    'RMSE': [lr_rmse, rf_rmse],
    'MAE': [lr_mae, rf_mae]
})
print("\nModel Comparison:\n", comparison)

df.to_csv("uber_processed.csv", index=False)
print("\nProcessed dataset saved as 'uber_processed.csv'")

