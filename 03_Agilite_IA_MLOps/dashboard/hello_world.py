#!/usr/bin/env python3
"""
Simple Hello World Dashboard to test Streamlit
"""

import streamlit as st

st.title("🌍 Hello World Dashboard")
st.write("This is a simple test to verify Streamlit is working!")

st.header("📊 Test Section")
st.write("If you can see this, Streamlit is working correctly!")

st.subheader("🧪 Interactive Test")
name = st.text_input("Enter your name:")
if name:
    st.success(f"Hello {name}! 👋")

st.subheader("📈 Simple Chart")
import pandas as pd
import numpy as np

# Create sample data
data = pd.DataFrame({
    'x': range(10),
    'y': np.random.randn(10)
})

st.line_chart(data)

st.info("✅ If you see this message, the dashboard is working!")
