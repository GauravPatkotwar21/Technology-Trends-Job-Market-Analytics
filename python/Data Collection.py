import requests
from bs4 import BeautifulSoup
import pandas as pd

# IBM Official Case-Sensitive URL ('P' aur 'L' Capital hai)
url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DA0321EN-SkillsNetwork/labs/datasets/Programming_Languages.html"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    soup = BeautifulSoup(response.text, "html.parser")
    table = soup.find("table")
    
    data = []
    for row in table.find_all("tr")[1:]:  # Skip header
        cols = row.find_all("td")
        if len(cols) >= 4:
            language = cols[1].text.strip()
            created_by = cols[2].text.strip()
            salary = cols[3].text.strip().replace('$', '').replace(',', '').strip()
            
            data.append({
                "Language": language,
                "Created_By": created_by,
                "Average_Annual_Salary_USD": float(salary)
            })
            
    df = pd.DataFrame(data)
    df.to_csv("popular_languages_salary.csv", index=False)
    print("Success! Data Scraped successfully:")
    print(df)
else:
    print(f"Failed with Status Code: {response.status_code}")






 

# 1. Official Jobs API Endpoint
api_url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DA0321EN-SkillsNetwork/labs/module%201/Accessing%20Data%20Using%20APIs/jobs.json"

response = requests.get(api_url)

if response.status_code == 200:
  jobs_data = response.json()

  # Target programming technologies to count
  target_languages = [
      "Python",
      "Java",
      "C++",
      "JavaScript",
      "SQL",
      "R",
      "Go",
      "TypeScript",
  ]
  language_demand = {lang: 0 for lang in target_languages}

  # 2. Iterate and match skills
  for job in jobs_data:
    key_skills = job.get("Key Skills", "").lower()
    for lang in target_languages:
      if lang.lower() in key_skills:
        language_demand[lang] += 1

  # 3. DataFrame aur CSV me export karein
  df_jobs = pd.DataFrame(
      list(language_demand.items()),
      columns=["Language", "Job_Postings_Count"],
  ).sort_values(by="Job_Postings_Count", ascending=False)

  df_jobs.to_csv("jobs_by_language.csv", index=False)
  print("Task 1.2 Successful! Job postings demand dataset created:\n")
  print(df_jobs)
else:
  print(f"API Request Failed! Status: {response.status_code}")







  import numpy as np


# 1. Dataset लोड करें
dataset_url = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DA0321EN-SkillsNetwork/labs/Unstructured%20Data/m1_survey_data.csv"
print("Downloading and loading dataset...")
df = pd.read_csv(dataset_url)

print("Original Shape:", df.shape)

# ---------------------------------------------------------
# Step 1: Duplicate Rows ढूँढना और हटाना
# ---------------------------------------------------------
duplicate_count = df.duplicated().sum()
print(f"\n1. Duplicates:")
print(f"   Total duplicate rows found: {duplicate_count}")

# Duplicates हटाएं
df.drop_duplicates(inplace=True)
print(f"   Shape after dropping duplicates: {df.shape}")

# ---------------------------------------------------------
# Step 2: Missing Values ढूँढना और Impute करना
# ---------------------------------------------------------
print(f"\n2. Missing Values:")
print(f"   Missing values in 'WorkLoc' before: {df['WorkLoc'].isnull().sum()}")

# 'WorkLoc' का सबसे ज़्यादा आने वाला मान (Mode) निकालें
workloc_mode = df['WorkLoc'].mode()[0]
print(f"   Most frequent value (Mode) for WorkLoc: '{workloc_mode}'")

# Missing values को Mode से भरें
df['WorkLoc'].fillna(workloc_mode, inplace=True)
print(f"   Missing values in 'WorkLoc' after: {df['WorkLoc'].isnull().sum()}")

# ---------------------------------------------------------
# Step 3: Compensation Normalization
# ---------------------------------------------------------
print(f"\n3. Compensation Normalization:")
print("   Unique CompFreq values and counts:")
print(df['CompFreq'].value_counts(dropna=False))


# Yearly, Monthly, Weekly को एक साल के वेतन में बदलना
def normalize_compensation(row):
  freq = row['CompFreq']
  total = row['CompTotal']

  if pd.isna(total) or pd.isna(freq):
    return np.nan
  if freq == 'Yearly':
    return total
  elif freq == 'Monthly':
    return total * 12
  elif freq == 'Weekly':
    return total * 52
  return np.nan


df['NormalizedAnnualCompensation'] = df.apply(normalize_compensation, axis=1)

# Check median normalized annual compensation
median_comp = df['NormalizedAnnualCompensation'].median()
print(
    f"\n   Median Normalized Annual Compensation: ${median_comp:,.2f}"
)

# ---------------------------------------------------------
# Step 4: Cleaned Data Save करें
# ---------------------------------------------------------
output_filename = "m2_survey_cleaned.csv"
df.to_csv(output_filename, index=False)
print(f"\nSuccess! Cleaned dataset saved as '{output_filename}'")
print(f"Final Data Shape: {df.shape}")