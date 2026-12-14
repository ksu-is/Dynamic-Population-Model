import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
from countries import countries
import importlib
import ethnicity

importlib.reload(ethnicity)

from ethnicity import ethnic_data, ethnic_sources

# Dashboard configuration
st.set_page_config(
    page_title="Dynamic Population Model",
    layout="wide"
)

st.title("Dynamic Population Model")

# Load UN dataset
@st.cache_data
def load_data():
    file = Path(__file__).parent / "wpp2024.csv"

    with file.open("rb") as f:
        compressed = f.read(2) == b"\x1f\x8b"

    return pd.read_csv(
        file,
        compression="gzip" if compressed else None,
        low_memory=False
    )

un_data = load_data()
ethnicity_df = pd.read_csv(Path(__file__).parent / "uk_ethnicity.csv")
quantmig_df = pd.read_csv(Path(__file__).parent / "quantmig.csv")

# Standardize country identifiers
country_codes = {
    "United States": "USA",
    "Canada": "CAN",
    "Mexico": "MEX",
    "United Kingdom": "GBR",
    "Ireland": "IRL",
    "France": "FRA",
    "Germany": "DEU",
    "Spain": "ESP",
    "Portugal": "PRT",
    "Belgium": "BEL",
    "Netherlands": "NLD",
    "Switzerland": "CHE",
    "Italy": "ITA",
    "Russia": "RUS",
    "Poland": "POL",
    "Czechia": "CZE",
    "Hungary": "HUN",
    "Sweden": "SWE",
    "Norway": "NOR",
    "Denmark": "DNK",
    "Finland": "FIN",
    "Iceland": "ISL",
    "Japan": "JPN",
    "China": "CHN",
    "South Korea": "KOR",
    "Singapore": "SGP",
    "Thailand": "THA",
    "India": "IND",
    "Saudi Arabia": "SAU",
    "UAE": "ARE",
    "Qatar": "QAT",
    "Iran": "IRN",
    "Egypt": "EGY",
    "Turkey": "TUR",
    "Israel": "ISR",
    "Nigeria": "NGA",
    "South Africa": "ZAF",
    "Australia": "AUS",
    "New Zealand": "NZL"
}

# Sidebar navigation
st.sidebar.header("Selection Options")

region = st.sidebar.selectbox(
    "Select a region", list(countries.keys())
)

country = st.sidebar.selectbox(
    "Select a country", countries[region]
)

start_year, end_year = st.sidebar.slider(
    "Select a year range",
    1950, 2100, (1950, 2100)
)

# Filter dataset by country and year
country_data = un_data[
    (un_data["ISO3_code"] == country_codes[country]) &
    (un_data["Time"] >= start_year) &
    (un_data["Time"] <= end_year) &
    (un_data["Variant"].isin(["Estimates", "Medium"]))
].copy()

country_data = country_data.sort_values("Time")

# Convert population from thousands to people
country_data["Population"] = (
    country_data["TPopulation1July"] * 1000
)

# Check data availability
if country_data.empty:
    st.warning("No data available for this selection.")
    st.stop()

# Population visualization
st.header(f"Population of {country}")

fig = px.line(
    country_data,
    x="Time",
    y="Population",
    labels={"Time": "Year"},
    title=f"{country}: {start_year}-{end_year}"
)

# Enable interactive range slider
fig.update_xaxes(rangeslider_visible=True)

# Distinguish estimates from projections
if start_year < 2024 <= end_year:
    fig.add_vline(
        x=2024,
        line_dash="dash",
        annotation_text="Projections begin"
    )

st.plotly_chart(fig)

# Individual year selection
selected_year = st.selectbox(
    "Select a year for detailed statistics",
    country_data["Time"].unique()
)

year_data = country_data[
    country_data["Time"] == selected_year
].iloc[0]

# Demographic indicator selection
st.sidebar.header("Demographic Indicators")

indicators = {
    "Total population": ("Population", 1, 0),
    "Fertility rate": ("TFR", 1, 2),
    "Birth rate per 1,000": ("CBR", 1, 2),
    "Death rate per 1,000": ("CDR", 1, 2),
    "Net migration": ("NetMigrations", 1000, 0),
    "Annual births": ("Births", 1000, 0),
    "Annual deaths": ("Deaths", 1000, 0),
    "Life expectancy": ("LEx", 1, 2),
    "Median age": ("MedianAgePop", 1, 2),
    "Population growth rate (%)": ("PopGrowthRate", 1, 2)
}

st.header(f"Demographic Statistics: {selected_year}")

if selected_year >= 2024:
    st.caption("Projected demographic statistics")
else:
    st.caption("Historical demographic estimates")

# Display selected indicators
for name, details in indicators.items():

    column, multiplier, decimals = details

    if st.sidebar.checkbox(name, value=True):

        value = year_data.get(column)

        if pd.isna(value):
            st.metric(name, "N/A")

        else:
            value = value * multiplier
            st.metric(name, f"{value:,.{decimals}f}")

# Data source
st.caption("Source: UN World Population Prospects 2024")

# Ethnic composition dashboard
st.header("Ethnic and Migration Background")

if country != "United Kingdom":
    for _, row in quantmig_df.iterrows():
        if row["country"] == country and row["year"] > 2021:
            foreign = float(row["value"])
            ethnic_data.setdefault(country, {})[int(row["year"])] = {
                "Native-born": 100 - foreign,
                "Foreign-born": foreign
            }
if country in ethnic_data:
    if country == "United Kingdom":
        for year, group in ethnicity_df.groupby("Year"):
            if year > 2021:
                ethnic_data[country][int(year)] = (
                    group.set_index("Ethnicity")["Population"]
                    / group["Population"].sum() * 100
                ).to_dict()
    ethnic_year = st.selectbox(
        "Select ethnic data year",
        sorted(ethnic_data[country].keys())
    )

    composition = ethnic_data[country][ethnic_year]
    if country == "United Kingdom" and ethnic_year > 2021:
        st.caption(
            "Source: University of Leeds (ETHPOP). "
            "Projections based on the 2011 census. "
            "Does not account for more recent demographic changes."
        )

    elif country != "United Kingdom" and ethnic_year > 2021:
        if "Foreign-born" in composition:
            st.caption(
                "Source: QuantMig (2023), baseline migration scenario. "
                "Population by birthplace, not ethnicity."
            )
     

    ethnic_df = pd.DataFrame({
        "Group": list(composition.keys()),
        "Percentage": list(composition.values())
    })

    pie = px.pie(
        ethnic_df,
        names="Group",
        values="Percentage",
        title=f"{country}: {ethnic_year}",
        hole=0.3
    )

    st.plotly_chart(pie)

    # Ethnic composition over time
    records = []

    for year, groups in ethnic_data[country].items():
        for group, percentage in groups.items():
            records.append({
                "Year": year,
                "Group": group,
                "Percentage": percentage
            })

    trend_df = pd.DataFrame(records)

    ethnic_line = px.line(
        trend_df,
        x="Year",
        y="Percentage",
        color="Group",
        markers=True,
        title="Ethnic Composition Over Time"
    )

    st.plotly_chart(ethnic_line)

    st.caption(ethnic_sources[country])

    st.caption(
        "Lines connect available data points. "
        "Intermediate years are not measured values."
    )

else:
    st.info("Ethnic data unavailable for this country.")

# Custom population simulation
st.header("Custom Population Simulation")

birth_rate = st.slider(
    "Birth rate per 1,000", 0.0, 60.0, 12.0
)

death_rate = st.slider(
    "Death rate per 1,000", 0.0, 60.0, 10.0
)

migration = st.number_input(
    "Annual net migration", value=0,
    step=1000
)

years = st.slider("Simulation years", 1, 100, 50)

population = float(year_data["Population"])
results = [population]

for i in range(years):
    population = max(
        0,
        population
        + population * (birth_rate - death_rate) / 1000
        + migration
    )
    results.append(population)

simulation = pd.DataFrame({
    "Year": range(
        int(selected_year),
        int(selected_year) + years + 1
    ),
    "Population": results
})

st.plotly_chart(
    px.line(
        simulation,
        x="Year",
        y="Population",
        title=f"Custom Projection: {country}"
    )
)

st.caption(
    "Hypothetical simulation using constant demographic "
    "rates. Not an official UN projection."
)


    "Hypothetical simulation using constant demographic "
    "rates. Not an official UN projection."
)
