import pandas as pd
import numpy as np
import sqlite3
import os
from database.db_manager import DatabaseManager
from processor.calculator import StockCalculator
from data_sources.connectors import YahooFinanceSource

def test_full_flow():
    db_path = "test_screener.db"
    if os.path.exists(db_path):
        os.remove(db_path)
    
    print("1. Initializing DB...")
    db = DatabaseManager(db_path)
    calc = StockCalculator()
    
    ticker = "BBCA.JK"
    print(f"2. Fetching {ticker}...")
    raw_df = YahooFinanceSource.fetch_history(ticker, period="1mo")
    
    if raw_df is None or raw_df.empty:
        print("FAILED: No data fetched.")
        return

    print("3. Calculating metrics...")
    processed_df = calc.calculate_metrics(raw_df)
    
    print("4. Preparing for DB...")
    db_df = processed_df.rename(columns={'Date': 'date', 'Close': 'close'})
    db_df = db_df[['date', 'close', 'ma5', 'ma20', 'ma50', 'bb_upper', 'bb_lower', 'sto_k', 'sto_d']]
    
    print("5. Saving to DB...")
    try:
        db.save_data(db_df, ticker)
        print("SUCCESS: Data saved.")
    except Exception as e:
        print(f"FAILED: Save error: {e}")
        return

    print("6. Reading from DB...")
    final_df = db.get_ticker_data(ticker)
    print(f"SUCCESS: Read {len(final_df)} rows.")
    print("Columns in final_df:", final_df.columns.tolist())
    
    if not final_df.empty:
        latest = final_df.iloc[-1]
        print(f"Latest close: {latest['close']}")
        print(f"Latest MA5: {latest['ma5']}")

    # Clean up
    if os.path.exists(db_path):
        os.remove(db_path)

if __name__ == "__main__":
    test_full_flow()
