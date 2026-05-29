from transform import transform_data
from load import load_data

print("Starting ETL Pipeline...")

df = transform_data()

load_data(df)

print("ETL Pipeline Completed Successfully!")