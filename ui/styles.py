import streamlit as st

def apply_custom_styles():
    st.markdown("""
        <style>
        .stMetric {
            background-color: #1e2130;
            padding: 15px;
            border-radius: 10px;
            border-left: 5px solid #00ffcc;
        }
        .stPlotlyChart {
            border: 1px solid #30333d;
            border-radius: 10px;
        }
        </style>
    """, unsafe_allow_html=True)
