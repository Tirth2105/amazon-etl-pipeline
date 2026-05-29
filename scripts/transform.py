import pandas as pd


def transform_data():

    # Read dataset
    df = pd.read_csv('../data/amazon.csv')

    print("\nOriginal Data Types:\n")
    print(df.dtypes)

    # Clean discounted_price
    df['discounted_price'] = (
        df['discounted_price']
        .str.replace('₹', '', regex=False)
        .str.replace(',', '', regex=False)
        .astype(float)
    )

    # Clean actual_price
    df['actual_price'] = (
        df['actual_price']
        .str.replace('₹', '', regex=False)
        .str.replace(',', '', regex=False)
        .astype(float)
    )

    # Clean discount_percentage
    df['discount_percentage'] = (
        df['discount_percentage']
        .str.replace('%', '', regex=False)
        .astype(float)
    )

    # Convert rating
    df['rating'] = pd.to_numeric(df['rating'], errors='coerce')

    # Clean rating_count
    df['rating_count'] = (
        df['rating_count']
        .astype(str)
        .str.replace(',', '', regex=False)
    )

    df['rating_count'] = pd.to_numeric(
        df['rating_count'],
        errors='coerce'
    )

    # Remove missing values
    df.dropna(inplace=True)

    print("\nCleaned Data Types:\n")
    print(df.dtypes)

    print("\nCleaned Dataset:\n")
    print(df.head())

    return df


if __name__ == "__main__":
    transform_data()