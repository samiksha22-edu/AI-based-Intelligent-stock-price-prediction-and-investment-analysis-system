import yfinance as yf

symbols = [
    "HINDUNILVR.NS"
]

for symbol in symbols:
    print("\nTesting:", symbol)

    data = yf.download(
        symbol,
        period="1mo",
        progress=False
    )

    if data.empty:
        print("❌ No data")
    else:
        print("✅ Data available")
        print(data.tail())
            # Save CSV
        filename = f"indian_stock_datasets/Hindustan_Unilever.csv"
        data.to_csv(filename)