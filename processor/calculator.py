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
        if bb is not None and not bb.empty:
            # Column names can vary, using iloc is more robust: 
            # 0: BBL, 1: BBM, 2: BBU, 3: BBB, 4: BBP
            df['bb_upper'] = bb.iloc[:, 2]
            df['bb_lower'] = bb.iloc[:, 0]

        # Stochastic
        stoch = ta.stoch(df['High'], df['Low'], df['Close'], k=14, d=3)
        if stoch is not None and not stoch.empty:
            # 0: STOCHk, 1: STOCHd
            df['sto_k'] = stoch.iloc[:, 0]
            df['sto_d'] = stoch.iloc[:, 1]

        # Cleanup: handle NaNs (e.g., from initial MA periods)
        # We might want to keep them or drop them depending on requirement
        return df.dropna(subset=['Close'])
