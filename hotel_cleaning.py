import os
import glob
import pandas as pd

csvs = glob.glob("*.csv")
if not csvs:
    raise FileNotFoundError("No CSV files found in the project folder. Place the Kaggle CSV here.")
csv_file = csvs[0]
print(f"Loading CSV: {csv_file}")

df = pd.read_csv(csv_file)
print("Loaded shape:", df.shape)
print("First 5 rows:")
print(df.head())

print("\nColumns:")
print(df.columns.tolist())

df = df.drop_duplicates()

df['country'] = df['country'].fillna('Unknown')
df['agent'] = df['agent'].fillna('Unknown')
df['company'] = df['company'].fillna('Unknown')
df['children'] = df['children'].fillna(df['children'].median())

df['reservation_status_date'] = pd.to_datetime(df['reservation_status_date'])

df['total_guests'] = df['adults'] + df['children'] + df['babies']

df = df.drop_duplicates()

for col in ['hotel', 'country', ' reservation_status']:
    if col in df.columns:
        df[col] = df[col].astype(str).str.strip()

for col in ['reservation_status_date', 'arrival_date', 'booking_date']:
    if col in df.columns:
        df[col] = pd.to_datetime(df[col], errors='coerce')

for col in ['country', 'agent', 'company']:
    if col in df.columns:
        df[col] = df[col].fillna('Unknown')

numeric_cols = df.select_dtypes(include='number').columns
for col in numeric_cols:
    if df[col].isna().any():
        df[col] = df[col].fillna(df[col].median())

out_file = "hotel_bookings_cleaned.csv"
df.to_csv(out_file, index=False)
print(f"\nSaved cleaned dataset to: {out_file}")    

print(df.info())
print(df.isna().sum())
print(df.head())