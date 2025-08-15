
import streamlit as st
import pandas as pd
import numpy as np

st.title("ETF Dashboard (Phase 1)")

# Placeholder for data
st.write("## ETF Data Preview")
data = pd.DataFrame({
    'Date': pd.date_range(start='2024-01-01', periods=5),
    'Price': np.random.rand(5) * 100
})
st.dataframe(data)

# TODO: Replace with real ETF data using yfinance
# TODO: Add plotly chart
