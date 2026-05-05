import streamlit as st
from database.db_manager import DatabaseManager
from processor.calculator import StockCalculator
from data_sources.connectors import YahooFinanceSource, GoApiSource
from ui.components import UIComponents
import pandas as pd

from ui.styles import apply_custom_styles

def main():
    # Setup
    db = DatabaseManager()
    calc = StockCalculator()
    ui = UIComponents()
    
    ui.header()
    apply_custom_styles()
    
    # Slicing: Form
    ticker, source_name, ma_on, bb_on, submit = ui.sidebar_form()
    
    if submit:
        st.info(f"Processing {ticker} using {source_name}...")
        
        # Arsitektur: Data Flow (Check DB first)
        existing_data = db.get_ticker_data(ticker)
        
        # If no data or we want fresh data (for demo, we fetch if empty)
        if existing_data.empty:
            st.write("Fetching new data from source...")
            
            # Data Source
            if source_name == "Yahoo Finance":
                raw_df = YahooFinanceSource.fetch_history(ticker)
            else:
                raw_df = None # Mock
            
            if raw_df is not None:
                # Pre-calculation
                processed_df = calc.calculate_metrics(raw_df)
                
                # Database: Save processed data
                # We rename columns to match DB schema
                db_df = processed_df.rename(columns={
                    'Date': 'date',
                    'Close': 'close'
                })
                # Select only columns in DB
                db_df = db_df[['date', 'close', 'ma5', 'ma20', 'ma50', 'bb_upper', 'bb_lower', 'sto_k', 'sto_d']]
                
                db.save_data(db_df, ticker)
                st.success("Data processed and saved to database.")
                
                # Refresh data from DB to ensure we follow the "Select only" rule
                final_df = db.get_ticker_data(ticker)
            else:
                st.error("Failed to fetch data. Check ticker symbol or source.")
                return
        else:
            st.write("Using pre-calculated data from database.")
            final_df = existing_data

        # Slicing: Chart (Connected via the logic above)
        ui.render_chart(final_df, ticker)
        
        # Screener Result (Latest Data)
        st.subheader("Screener Result (Latest Data)")
        latest = final_df.iloc[-1]
        
        col1, col2, col3 = st.columns(3)
        with col1:
            # Formatting price with thousand separator (Indonesian style)
            formatted_price = f"Rp {latest['close']:,.0f}".replace(",", ".")
            st.metric("Price", formatted_price)
        with col2:
            try:
                if pd.isna(latest['ma5']) or pd.isna(latest['ma20']):
                    signal = "WAIT"
                else:
                    signal = "BUY" if latest['ma5'] > latest['ma20'] else "SELL"
            except:
                signal = "UNKNOWN"
            st.metric("MA Signal", signal)
        with col3:
            try:
                if pd.isna(latest['close']) or pd.isna(latest['bb_upper']) or pd.isna(latest['bb_lower']):
                    bb_pos = "Neutral"
                else:
                    bb_pos = "Upper" if latest['close'] > latest['bb_upper'] else ("Lower" if latest['close'] < latest['bb_lower'] else "Neutral")
            except:
                bb_pos = "UNKNOWN"
            st.metric("BB Position", bb_pos)

    # Multi-Stock Screener (Optional feature for better UX)
    st.markdown("---")
    st.subheader("🚀 Bulk Screener (Top Tickers)")
    if st.button("Scan Top Tickers"):
        top_tickers = ["BBCA.JK", "BBRI.JK", "TLKM.JK", "ASII.JK", "GOTO.JK"]
        results = []
        
        progress_bar = st.progress(0)
        for i, t in enumerate(top_tickers):
            data = db.get_ticker_data(t)
            if data.empty:
                # Auto-fetch if not in DB
                df_raw = YahooFinanceSource.fetch_history(t)
                if df_raw is not None:
                    df_proc = calc.calculate_metrics(df_raw)
                    db_df = df_proc.rename(columns={'Date': 'date', 'Close': 'close'})
                    db_df = db_df[['date', 'close', 'ma5', 'ma20', 'ma50', 'bb_upper', 'bb_lower', 'sto_k', 'sto_d']]
                    db.save_data(db_df, t)
                    data = db.get_ticker_data(t)
            
            if not data.empty:
                last = data.iloc[-1]
                # Robust Calculation for Bulk Results
                try:
                    ma_signal = "WAIT" if pd.isna(last['ma5']) or pd.isna(last['ma20']) else ("BUY" if last['ma5'] > last['ma20'] else "SELL")
                    bb_status = "Neutral" if pd.isna(last['close']) or pd.isna(last['bb_upper']) else ("Overbought" if last['close'] > last['bb_upper'] else ("Oversold" if last['close'] < last['bb_lower'] else "Neutral"))
                    sto_k = f"{last['sto_k']:.2f}" if not pd.isna(last['sto_k']) else "N/A"
                except:
                    ma_signal, bb_status, sto_k = "ERROR", "ERROR", "N/A"

                results.append({
                    "Ticker": t,
                    "Price": f"Rp {last['close']:,.0f}".replace(",", "."),
                    "MA Signal": ma_signal,
                    "Stoik K": sto_k,
                    "BB Status": bb_status
                })
            progress_bar.progress((i + 1) / len(top_tickers))
            
        st.table(pd.DataFrame(results))

if __name__ == "__main__":
    main()
