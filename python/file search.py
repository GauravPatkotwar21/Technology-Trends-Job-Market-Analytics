import os
import subprocess

file_name = "m3_survey_no_outliers.csv"

# Current location find karke Explorer me open karna
if os.path.exists(file_name):
  full_path = os.path.abspath(file_name)
  print(f"Opening in File Explorer: {full_path}")
  # Windows Explorer kholkar file ko select karega
  subprocess.run(f'explorer /select,"{full_path}"')
else:
  # Poori drive me dhoondhna
  print(f"Searching in E: drive...")
  found = False
  for root, dirs, files in os.walk(r"E:\Data Ana 2026"):
    if file_name in files:
      target = os.path.join(root, file_name)
      print(f"Found at: {target}")
      subprocess.run(f'explorer /select,"{target}"')
      found = True
      break
  if not found:
    print(
        "File generate nahi hui hai. Module 3 script dobara run karne ki"
        " zarurat hai."
    )