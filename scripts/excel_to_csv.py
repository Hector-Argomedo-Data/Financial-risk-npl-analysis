import os
import pandas as pd
from google.colab import drive

drive.mount('/content/drive')

project_path = '/content/drive/MyDrive/Case_Study_1_Bank_Delinquency/Spreadsheets/Ready_Months'
csv_output_path = os.path.join(project_path, 'CSV')

if not os.path.exists(csv_output_path):
    os.makedirs(csv_output_path)
    print(f"Folder created: {csv_output_path}")

processed_files = 0

for root, dirs, files in os.walk(project_path):
    if 'CSV' in root or 'original' in root.lower():
        continue
    for file in files:
        if file.endswith('.xlsx') or file.endswith('.xls'):
            excel_path = os.path.join(root, file)
            try:
                xls = pd.ExcelFile(excel_path)
                for sheet_name in xls.sheet_names:
                    df = pd.read_excel(xls, sheet_name=sheet_name)
                    csv_name = (
                        f"{sheet_name}.csv"
                        if len(xls.sheet_names) > 1
                        else f"{os.path.splitext(file)[0]}.csv"
                    )
                    output_path = os.path.join(csv_output_path, csv_name)
                    df.to_csv(output_path, index=False, encoding='utf-8')
                    print(f"✅ Converted: {csv_name}")
                    processed_files += 1
            except Exception as e:
                print(f"❌ Failed {file}: {e}")

print(f"\nSuccessfully completed in /CSV: {processed_files}")
