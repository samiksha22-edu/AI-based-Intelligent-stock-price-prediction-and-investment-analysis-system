# Install first:
# pip install yfinance pandas

import yfinance as yf
import os

# 10 Indian companies and their Yahoo Finance ticker symbols
companies = {
    "Reliance": "RELIANCE.NS",
    "TCS": "TCS.NS",
    "Infosys": "INFY.NS",
    "HDFC_Bank": "HDFCBANK.NS",
    "ICICI_Bank": "ICICIBANK.NS",
    "SBI": "SBIN.NS",
    "ITC": "ITC.NS",
    "Larsen_Toubro": "LT.NS",
    "Bharti_Airtel": "BHARTIARTL.NS",
    "Hindustan_Unilever": "HINDUNILVR.NS"
}

# Create folder for datasets
os.makedirs("indian_stock_datasets", exist_ok=True)

# Download data
for company, ticker in companies.items():

    print(f"Downloading {company} ({ticker})...")

    data = yf.download(
        ticker,
        start="2015-01-01",
        end="2026-08-25",
        auto_adjust=False
    )

    # Save CSV
    filename = f"dataset/{company}.csv"
    data.to_csv(filename)

    print(f"Saved: {filename}")
    print(f"Records: {len(data)}")
    print("-" * 50)

print("All 10 datasets downloaded successfully!")