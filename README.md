# AI-Based-Intelligent-stock-price-prediction-and-investment-analysis-system
AI-based stock price prediction using LSTM and sentiment analysis
# 📈 Indian Stock Price Prediction

Ye project Indian Stock Market ke top 10 companies ke stock price ko predict karta hai. Isme **LSTM (Deep Learning)** model ka use kiya gaya hai jo pichle 60 din ke data se agle din ka price predict karta hai.

## 🚀 Features
- Top 10 Indian Companies ka live data (Yahoo Finance se)
- LSTM Model se Price Prediction
- Django Web App me Interactive Graph
- 60 Days History + Next Day Prediction

## 🏢 Companies Included
1. RELIANCE.NS - Reliance Industries
2. TCS.NS - Tata Consultancy Services
3. INFY.NS - Infosys
4. HDFCBANK.NS - HDFC Bank
5. ICICIBANK.NS - ICICI Bank
6. HINDUNILVR.NS - Hindustan Unilever
7. ITC.NS - ITC Limited
8. SBIN.NS - State Bank of India
9. BAJFINANCE.NS - Bajaj Finance
10. TITAN.NS - Titan Company

## 🛠️ Tech Stack
- **Python** - Main Language
- **Django** - Web Framework
- **TensorFlow / Keras** - LSTM Model
- **YFinance** - Stock Data
- **Pandas, NumPy** - Data Processing
- **Matplotlib** - Graphs

## 📁 Project Structure
stockPricePrediction/
├── dataset.py          - Yahoo Finance se data download karta hai
├── dataset1.py         - Data cleaning
├── lstm_training.py    - LSTM Model Training
├── prediction.py       - Prediction Logic
├── manage.py           - Django Server
└── indian_stock_datasets/ - Downloaded CSV Files

## ⚙️ Installation

1. Repo Clone Karo
```bash
git clone https://github.com/TanmayChaturvedi11/StockPricePrediction.git
cd StockPricePrediction
