import pandas as pd
import pandas_ta as ta

class StockCalculator:
    @staticmethod
    def calculate_metrics(df):
        """
        Calculates MA, BB, and Stochastic for a given OHLC dataframe.
        """
        if df.empty:
            return df

        # Ensure index is datetime if needed, but we'll work with columns
        # Moving Averages
        df['ma5'] = ta.sma(df['Close'], length=5)
        df['ma20'] = ta.sma(df['Close'], length=20)
        df['ma50'] = ta.sma(df['Close'], length=50)

        # Bollinger Bands
        bb = ta.bbands(df['Close'], length=20, std=2)
        if bb is not None:
            df['bb_upper'] = bb['BBU_20_2.0']
            df['bb_lower'] = bb['BBL_20_2.0']

        # Stochastic
        stoch = ta.stoch(df['High'], df['Low'], df['Close'], k=14, d=3)
        if stoch is not None:
            df['sto_k'] = stoch['STOCHk_14_3_3']
            df['sto_d'] = stoch['STOCHd_14_3_3']

        # Cleanup: handle NaNs (e.g., from initial MA periods)
        # We might want to keep them or drop them depending on requirement
        return df.dropna(subset=['Close'])
