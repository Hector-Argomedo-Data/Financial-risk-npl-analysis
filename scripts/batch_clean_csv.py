import glob
import os
import pandas as pd

# Google Drive paths
source_folder = "/content/drive/MyDrive/Case_Study_1_Bank_Delinquency/CSV"
destination_folder = "/content/drive/MyDrive/Case_Study_1_Bank_Delinquency/Clean_CSV"

os.makedirs(destination_folder, exist_ok=True)

# Recursively search all CSV subfolders
files = glob.glob(os.path.join(source_folder, "**/*.csv"), recursive=True)

print(f"🚀 Starting batch processing of {len(files)} files...\n")

for file_path in files:
    # Preserve subfolder structure when saving
    relative_path = os.path.relpath(file_path, source_folder)
    output_path = os.path.join(destination_folder, relative_path)

    # Create destination subfolder if it does not exist
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Load CSV
    df = pd.read_csv(file_path)

    # A) Data cleaning: Round numeric columns (floats) to integers
    for col in df.select_dtypes(include=["float64", "float32"]).columns:
        df[col] = df[col].round(0)  # Round to 0 decimal places

    # B) Save clean CSV back to Drive
    df.to_csv(output_path, index=False, encoding="utf-8")

    print(f"✅ Processed: {relative_path}")
