import sqlite3
import pandas as pd
import os

class DatabaseManager:
    def __init__(self, db_path="screener.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS stock_data (
                    ticker TEXT,
                    date TEXT,
                    close REAL,
                    ma5 REAL,
                    ma20 REAL,
                    ma50 REAL,
                    bb_upper REAL,
                    bb_lower REAL,
                    sto_k REAL,
                    sto_d REAL,
                    PRIMARY KEY (ticker, date)
                )
            """)
            conn.execute("CREATE INDEX IF NOT EXISTS idx_ticker ON stock_data (ticker)")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_date ON stock_data (date)")

    def save_data(self, df, ticker):
        """
        Saves pre-calculated dataframe to DB.
        Expected columns: [date, close, ma5, ma20, ma50, bb_upper, bb_lower, sto_k, sto_d]
        """
        df = df.copy()
        df['ticker'] = ticker
        
        with sqlite3.connect(self.db_path) as conn:
            # Create a temporary table to hold the new data
            df.to_sql('temp_stock_data', conn, if_exists='replace', index=False)
            
            # Use INSERT OR REPLACE to merge temp data into main table
            # This handles the PRIMARY KEY (ticker, date) constraint gracefully
            conn.execute("""
                INSERT OR REPLACE INTO stock_data 
                (ticker, date, close, ma5, ma20, ma50, bb_upper, bb_lower, sto_k, sto_d)
                SELECT ticker, date, close, ma5, ma20, ma50, bb_upper, bb_lower, sto_k, sto_d 
                FROM temp_stock_data
            """)
            conn.execute("DROP TABLE temp_stock_data")
            # Handle duplicates if any by replacing (simple approach for this task)
            # In a real app, we'd use UPSERT or check existing dates

    def get_ticker_data(self, ticker):
        with sqlite3.connect(self.db_path) as conn:
            query = "SELECT * FROM stock_data WHERE ticker = ? ORDER BY date ASC"
            return pd.read_sql_query(query, conn, params=(ticker,))

    def screen_stocks(self, ma_condition=None, bb_condition=None):
        """
        Optimized SELECT query based on pre-calculated values.
        """
        query = "SELECT ticker, date, close, ma5, ma20, ma50 FROM stock_data WHERE date = (SELECT MAX(date) FROM stock_data)"
        # Logic for filtering can be added here
        with sqlite3.connect(self.db_path) as conn:
            return pd.read_sql_query(query, conn)
