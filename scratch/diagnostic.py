import streamlit as st
import pandas as pd
import yfinance as yf
import pandas_ta as ta
import sqlite3
import plotly
import requests

print("Checking imports...")
print(f"Pandas version: {pd.__version__}")
print(f"Yfinance version: {yf.__version__}")
print(f"Plotly version: {plotly.__version__}")

try:
    print("\nTesting YFinance fetch (BBCA.JK)...")
    ticker = yf.Ticker("BBCA.JK")
    df = ticker.history(period="5d")
    if df.empty:
        print("FAILED: Dataframe is empty. Check internet connection or ticker.")
    else:
        print(f"SUCCESS: Fetched {len(df)} rows.")
        print("Columns:", df.columns.tolist())
        df.reset_index(inplace=True)
        print("First date:", df['Date'].iloc[0])
        
        print("\nTesting Pandas-TA (SMA)...")
        sma = ta.sma(df['Close'], length=2)
        print("SMA result type:", type(sma))
        if sma is not None:
            print("SUCCESS: SMA calculated.")
        else:
            print("FAILED: SMA calculation returned None.")

except Exception as e:
    print(f"\nCRITICAL ERROR: {str(e)}")
    import traceback
    traceback.print_exc()
