# ---------------------------------------------------------
# DATA ANALYST INTERNSHIP - TASK 1: DATA CLEANING & PREPROCESSING
# ---------------------------------------------------------

import pandas as pd
import os

# ---------------------------------------------------------
# STEP 1: Check working directory and files
# ---------------------------------------------------------
print("📁 Current Working Directory:", os.getcwd())
print("📄 Files in this folder:", os.listdir())

# ---------------------------------------------------------
# STEP 2: Load the dataset
# ---------------------------------------------------------
input_file = 'input.xlsx'

if not os.path.exists(input_file):
    print(f"❌ Error: '{input_file}' not found!")
    print("Please create an Excel file named 'input.xlsx' in this folder.")
    exit()

df = pd.read_excel(input_file)
print("\n✅ Dataset loaded successfully!")
print("Initial shape:", df.shape)
print("\nFirst 5 rows:\n", df.head())

# ---------------------------------------------------------
# STEP 3: Check for missing values
# ---------------------------------------------------------
print("\n--- Missing Values Before Cleaning ---")
print(df.isnull().sum())

# Fill missing values (mean for numeric, mode for categorical)
for col in df.columns:
    if df[col].dtype.kind in 'inf':  # If numeric
        df[col].fillna(df[col].mean(), inplace=True)
    else:  # If categorical/text
        df[col].fillna(df[col].mode()[0], inplace=True)

print("\n✅ Missing values handled successfully!")

# ---------------------------------------------------------
# STEP 4: Remove duplicate rows
# ---------------------------------------------------------
initial_rows = df.shape[0]
df.drop_duplicates(inplace=True)
final_rows = df.shape[0]
print(f"\n✅ Removed {initial_rows - final_rows} duplicate rows.")

# ---------------------------------------------------------
# STEP 5: Standardize text formatting (e.g., gender, country)
# ---------------------------------------------------------
for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].str.strip().str.lower()

print("\n✅ Standardized text formatting.")

# ---------------------------------------------------------
# STEP 6: Fix date formats
# ---------------------------------------------------------
for col in df.columns:
    if df[col].dtype == 'object':
        try:
            df[col] = pd.to_datetime(df[col])
        except:
            continue

print("\n✅ Date columns converted to datetime format (if any found).")

# ---------------------------------------------------------
# STEP 7: Rename columns (clean and consistent)
# ---------------------------------------------------------
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
print("\n✅ Column names cleaned and standardized.")

# ---------------------------------------------------------
# STEP 8: Check and fix data types
# ---------------------------------------------------------
print("\n--- Data Types Before Fixing ---")
print(df.dtypes)

for col in df.columns:
    if df[col].dtype == 'object':
        try:
            df[col] = pd.to_numeric(df[col])
        except:
            continue

print("\n✅ Data types standardized where possible.")
print("\n--- Final Data Types ---")
print(df.dtypes)

# ---------------------------------------------------------
# STEP 9: Save the cleaned dataset
# ---------------------------------------------------------
output_path = os.path.join(os.getcwd(), 'cleaned_dataset.xlsx')
df.to_excel(output_path, index=False)
print(f"\n💾 Cleaned dataset saved as: {output_path}")

# ---------------------------------------------------------
# STEP 10: Summary
# ---------------------------------------------------------
print("\n--- SUMMARY OF CLEANING ---")
print(f"Initial rows: {initial_rows}")
print(f"Final rows: {final_rows}")
print(f"Duplicates removed: {initial_rows - final_rows}")
print(f"Final shape: {df.shape}")
print("\nFinal column names:")
for col in df.columns:
    print(f"- {col}")