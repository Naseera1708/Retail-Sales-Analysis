# Retail Sales Data Analysis
# Program 1: Dataset Exploration

import pandas as pd
import numpy as np
from pathlib import Path

# Locate the dataset
project_folder = Path(__file__).resolve().parents[1]

file_path = project_folder / "data" / "raw" / "Sample - Superstore.csv"

# Check whether the dataset exists
if not file_path.exists():
    print("Error: Dataset file not found!")
else:
    # Load the dataset
    df = pd.read_csv(file_path, encoding='cp1252')

    # Display the first five records
    print("\n--- FIRST FIVE RECORDS ---")
    print(df.head())

    # Display dataset dimensions
    print("\n--- DATASET SHAPE ---")
    print("Rows and Columns:", df.shape)

    # Display column names
    print("\n--- COLUMN NAMES ---")
    print(df.columns.tolist())

    # Display dataset information
    print("\n--- DATASET INFORMATION ---")
    df.info()

    # Display statistical summary
    print("\n--- STATISTICAL SUMMARY ---")
    print(df.describe())

    print("\nDataset exploration completed successfully!")
