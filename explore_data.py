import pandas as pd
import openpyxl

# Read the Excel file
df = pd.read_excel('Level_1.xlsx')

print("=" * 80)
print("DATA EXPLORATION - Level_1.xlsx")
print("=" * 80)
print(f"\nColumns: {df.columns.tolist()}")
print(f"\nShape: {df.shape}")
print(f"\nFirst 10 rows:")
print(df.head(10))
print(f"\nData types:")
print(df.dtypes)
print(f"\nBasic statistics:")
print(df.describe())
print(f"\nMissing values:")
print(df.isnull().sum())
print(f"\nUnique values per column:")
for col in df.columns:
    print(f"  {col}: {df[col].nunique()}")
