import pandas as pd

def extract_data():

    # Read CSV file
    df = pd.read_csv('../data/amazon.csv')

    # Show first 5 rows
    print("\nFirst 5 Rows:")
    print(df.head())

    # Show dataset shape
    print("\nDataset Shape:")
    print(df.shape)

    # Show column names
    print("\nColumn Names:")
    print(df.columns)

    return df

extract_data()