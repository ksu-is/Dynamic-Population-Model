import streamlit as st
from countries import countries

# Title
st.title("Dynamic Population Model")

# Region selection
region = st.selectbox("Select a region", list(countries.keys()))

# Country selection
country = st.selectbox("Select a country", countries[region])

# Date range selection
start_year, end_year = st.slider(
    "Select a year range",
    1950, 2100, (1950, 2100)
)

# Display user selections
st.write("Selected country:", country)
st.write("Year range:", start_year, "-", end_year)
