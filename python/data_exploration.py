import pandas as pd
import os

# Dataset directory
data_folder = "../datasets"

# Get CSV files
files = os.listdir(data_folder)

# Explore each dataset
for file in files:

    if file.endswith(".csv"):

        file_path = os.path.join(data_folder, file)

        df = pd.read_csv(file_path)

        print("\n" + "=" * 60)
        print("DATASET:", file)
        print("=" * 60)

        # Dataset dimensions
        print("\nShape:", df.shape)

        # Column information
        print("\nColumns:")
        print(df.columns.tolist())

        # Data types
        print("\nData Types:")
        print(df.dtypes)

        # Missing values
        print("\nMissing Values:")
        print(df.isnull().sum())

        # Duplicate records
        print("\nDuplicate Rows:")
        print(df.duplicated().sum())

        # First five records
        print("\nSample Records:")
        print(df.head())