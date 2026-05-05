import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots

class UIComponents:
    @staticmethod
    def header():
        st.set_page_config(page_title="Stock Screener Pro", layout="wide")
        st.markdown("""
            <style>
            .main {
                background-color: #0e1117;
                color: #ffffff;
            }
            .stButton>button {
                width: 100%;
                border-radius: 5px;
                height: 3em;
                background-color: #262730;
                color: white;
                border: 1px solid #4a4a4a;
            }
            .stButton>button:hover {
                border: 1px solid #00ffcc;
                color: #00ffcc;
            }
            </style>
        """, unsafe_allow_html=True)
        st.title("📈 Stock Screener Pro")
        st.markdown("---")

    @staticmethod
    def sidebar_form():
        with st.sidebar:
            st.header("🔍 Screener Form")
            ticker = st.text_input("Stock Ticker (e.g. BBCA.JK, AAPL)", value="BBCA.JK")
            source = st.selectbox("Data Source", ["Yahoo Finance", "GO API (Mock)"])
            
            st.subheader("Thresholds")
            ma_check = st.checkbox("MA Cross Strategy", value=True)
            bb_check = st.checkbox("BB Breakout", value=False)
            
            submit = st.button("Calculate & Show")
            return ticker, source, ma_check, bb_check, submit

    @staticmethod
    def render_chart(df, ticker):
        if df is None or df.empty:
            st.warning("No data available to plot.")
            return

        fig = make_subplots(rows=2, cols=1, shared_xaxes=True, 
                           vertical_spacing=0.03, subplot_titles=(f'{ticker} Analysis', 'Stochastic'), 
                           row_width=[0.3, 0.7])

        # Main Chart (Candlestick + MAs + BB)
        fig.add_trace(go.Candlestick(x=df['date'], open=df['close'], high=df['close'], low=df['close'], close=df['close'], name='Price'), row=1, col=1)
        
        # MAs
        fig.add_trace(go.Scatter(x=df['date'], y=df['ma5'], line=dict(color='blue', width=1), name='MA5'), row=1, col=1)
        fig.add_trace(go.Scatter(x=df['date'], y=df['ma20'], line=dict(color='orange', width=1), name='MA20'), row=1, col=1)
        fig.add_trace(go.Scatter(x=df['date'], y=df['ma50'], line=dict(color='red', width=1), name='MA50'), row=1, col=1)
        
        # BB
        fig.add_trace(go.Scatter(x=df['date'], y=df['bb_upper'], line=dict(color='rgba(173, 216, 230, 0.4)', dash='dash'), name='BB Upper'), row=1, col=1)
        fig.add_trace(go.Scatter(x=df['date'], y=df['bb_lower'], line=dict(color='rgba(173, 216, 230, 0.4)', dash='dash'), name='BB Lower'), row=1, col=1)

        # Stochastic
        fig.add_trace(go.Scatter(x=df['date'], y=df['sto_k'], line=dict(color='purple', width=1), name='Stoch K'), row=2, col=1)
        fig.add_trace(go.Scatter(x=df['date'], y=df['sto_d'], line=dict(color='grey', width=1, dash='dot'), name='Stoch D'), row=2, col=1)
        
        fig.update_layout(height=800, template="plotly_dark", showlegend=True, 
                          xaxis_rangeslider_visible=False)
        st.plotly_chart(fig, use_container_width=True)
