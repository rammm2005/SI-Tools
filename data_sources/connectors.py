import yfinance as yf
import pandas as pd
import requests

class YahooFinanceSource:
    @staticmethod
    def fetch_history(ticker, period="1y"):
        try:
            ticker_obj = yf.Ticker(ticker)
            df = ticker_obj.history(period=period)
            if df.empty:
                return None
            df.reset_index(inplace=True)
            # Normalize column names
            df['Date'] = df['Date'].dt.strftime('%Y-%m-%d')
            return df
        except Exception as e:
            print(f"Error fetching from Yahoo: {e}")
            return None

class GoApiSource:
    """
    Placeholder for GO API / Investa GO.
    Since we don't have the API key, this serves as an architecture demonstration.
    """
    def __init__(self, api_key=None):
        self.api_key = api_key
        self.base_url = "https://api.goapi.id/v1/stock" # Example URL

    def fetch_history(self, ticker):
        # Mocking the response architecture
        print(f"Fetching {ticker} from GO API...")
        # In real implementation:
        # response = requests.get(f"{self.base_url}/history?ticker={ticker}&api_key={self.api_key}")
        # return response.json()
        return None 
