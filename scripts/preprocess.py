# scripts/preprocess.py
import pandas as pd

def load_and_clean_data(filepath):
    df = pd.read_csv(filepath)

    # Convert Date column flexibly
    df['Date'] = pd.to_datetime(df['Date'], dayfirst=True, errors='coerce')
    df = df.dropna(subset=['Date'])   # Drop rows with invalid dates
    df = df.sort_values('Date')

    return df

if __name__ == "__main__":
    df = load_and_clean_data("../data/raw/BrentOilPrices.csv")
    
    # Print sample and info to confirm
    print(df.head())
    print("\nData Info:")
    print(df.info())
