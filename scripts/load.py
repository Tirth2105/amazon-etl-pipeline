import pandas as pd
from sqlalchemy import create_engine


def load_data(df):

    # PostgreSQL connection details
    username = 'postgres'
    password = 'Tbs%402105'
    host = 'localhost'
    port = '5432'
    database = 'amazon_etl'

    # Create connection
    engine = create_engine(
        f'postgresql://{username}:{password}@{host}:{port}/{database}'
    )

    # Load data into PostgreSQL
    df.to_sql(
        'amazon_products',
        engine,
        if_exists='replace',
        index=False
    )

    print("\nData loaded successfully into PostgreSQL!")


if __name__ == "__main__":
    print("Run from main.py")