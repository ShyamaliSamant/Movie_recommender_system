import pandas as pd

file_path = r"C:\Users\asus\Desktop\ML_project\data\raw\train.csv"

train_df = pd.read_csv(file_path)
print("✅ File loaded successfully!")
print(train_df.head())
