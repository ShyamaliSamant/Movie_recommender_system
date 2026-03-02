from sklearn.impute import SimpleImputer
import pandas as pd
file_path = r"C:\Users\asus\Desktop\ML_project\data\raw\train.csv"
df = pd.read_csv(file_path)

# Separate numeric and categorical columns
num_cols = df.select_dtypes(include=['int64', 'float64']).columns
cat_cols = df.select_dtypes(include=['object']).columns

# Impute numeric
num_imputer = SimpleImputer(strategy='median')
df[num_cols] = num_imputer.fit_transform(df[num_cols])

# Impute categorical
cat_imputer = SimpleImputer(strategy='most_frequent')
df[cat_cols] = cat_imputer.fit_transform(df[cat_cols])
# print(df)
from sklearn.preprocessing import OneHotEncoder

encoder = OneHotEncoder(drop='first', sparse_output=False)  # drop first to avoid dummy trap
encoded_cols = encoder.fit_transform(df[cat_cols])

# Convert back to DataFrame
encoded_df = pd.DataFrame(encoded_cols, columns=encoder.get_feature_names_out(cat_cols))

# Combine with original numeric data
df = pd.concat([df[num_cols], encoded_df], axis=1)
print(df)
