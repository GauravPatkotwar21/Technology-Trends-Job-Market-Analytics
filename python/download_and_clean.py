import io
import os
import numpy as np
import pandas as pd
import requests

# Multiple working mirrors for IBM survey dataset
urls = [
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DA0321EN-SkillsNetwork/labs/module%202/data/m1_survey_data.csv",
    "https://raw.githubusercontent.com/raghav-19/IBM-Data-Analyst-Capstone-Project/master/m1_survey_data.csv",
    "https://raw.githubusercontent.com/datasets/master/m1_survey_data.csv",
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DA0321EN-SkillsNetwork/labs/Unstructured%20Data/m1_survey_data.csv",
]

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    )
}

df = None
print("Connecting to dataset mirror...")

for link in urls:
  try:
    res = requests.get(link, headers=headers, timeout=15)
    if res.status_code == 200:
      print(f"Connected successfully to:\n{link}")
      df = pd.read_csv(io.StringIO(res.text))
      break
    else:
      print(f"Failed with {res.status_code}, trying next mirror...")
  except Exception as e:
    continue

if df is None:
  print(
      "Error: Internet issue ya sabhi links down hain. Local connection check"
      " karein."
  )
else:
  print("Raw Data Loaded! Shape:", df.shape)

  # 1. Duplicates Remove
  df.drop_duplicates(inplace=True)
  print("Shape after dropping duplicates:", df.shape)

  # 2. Impute WorkLoc with Mode
  workloc_mode = df["WorkLoc"].mode()[0]
  df["WorkLoc"] = df["WorkLoc"].fillna(workloc_mode)

  # 3. Compensation Normalization
  def normalize_comp(row):
    freq = row["CompFreq"]
    total = row["CompTotal"]
    if pd.isna(total) or pd.isna(freq):
      return np.nan
    if freq == "Yearly":
      return total
    elif freq == "Monthly":
      return total * 12
    elif freq == "Weekly":
      return total * 52
    return np.nan

  df["NormalizedAnnualCompensation"] = df.apply(normalize_comp, axis=1)

  # Impute median annual compensation for missing rows
  median_val = df["NormalizedAnnualCompensation"].median()
  df["NormalizedAnnualCompensation"] = df[
      "NormalizedAnnualCompensation"
  ].fillna(median_val)

  # 4. Save directly in the project folder
  output_file = "m2_survey_cleaned.csv"
  df.to_csv(output_file, index=False)

  print("\n" + "=" * 50)
  print(
      f"SUCCESS! '{output_file}' successfully generate hokar save ho gayi hai."
  )
  print(f"Total rows: {len(df)}")
  print(f"Saved at: {os.path.abspath(output_file)}")
  print("=" * 50)