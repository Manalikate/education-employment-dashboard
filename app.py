
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Education and Employment Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("Education and Employment in the United States")

st.write(
    "This dashboard explores how unemployment rates differ "
    "across education levels in the United States. "
    "The data comes from the Bureau of Labor Statistics (BLS)."
)

# Load the saved BLS data
@st.cache_data
def load_data():
    data = pd.read_csv(
        "data/employment_data.csv",
        parse_dates=["date"]
    )
    return data

df = load_data()

# Organize data by date and indicator
wide = df.pivot_table(
    index="date",
    columns="indicator",
    values="value",
    aggfunc="last"
).sort_index()

education = [
    "Less than High School",
    "High School",
    "Some College",
    "Bachelor's or Higher"
]

# Sidebar filters
st.sidebar.header("Dashboard Filters")

start_date = st.sidebar.date_input(
    "Start Date",
    value=wide.index.min().date(),
    min_value=wide.index.min().date(),
    max_value=wide.index.max().date()
)

end_date = st.sidebar.date_input(
    "End Date",
    value=wide.index.max().date(),
    min_value=wide.index.min().date(),
    max_value=wide.index.max().date()
)

selected_education = st.sidebar.multiselect(
    "Select Education Levels",
    education,
    default=education
)

if start_date > end_date:
    st.error("Start date must be before end date.")
    st.stop()

filtered = wide.loc[
    (wide.index.date >= start_date) &
    (wide.index.date <= end_date)
]

if filtered.empty:
    st.warning("No data available for this date range.")
    st.stop()

# Latest available values
latest = filtered.iloc[-1]

st.subheader("U.S. Labor Market Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "National Unemployment Rate",
    f"{latest['National Unemployment']:.1f}%"
)

col2.metric(
    "Total Nonfarm Employment",
    f"{latest['Nonfarm Employment'] / 1000:,.2f} Million"
)

gap = (
    latest["Less than High School"] -
    latest["Bachelor's or Higher"]
)

col3.metric(
    "Education Unemployment Gap",
    f"{gap:.1f} Percentage Points"
)

# Chart 1: Unemployment trends by education
st.subheader("Unemployment Trends by Education Level")

if selected_education:
    trend_data = filtered[selected_education].reset_index()

    fig1 = px.line(
        trend_data,
        x="date",
        y=selected_education,
        title="Unemployment Rates by Education",
        labels={
            "date": "Year",
            "value": "Unemployment Rate (%)",
            "variable": "Education Level"
        }
    )

    st.plotly_chart(fig1, use_container_width=True)
else:
    st.info("Please select at least one education level.")

# Chart 2: Latest unemployment rate comparison
st.subheader("Comparing Education Levels")

comparison = pd.DataFrame({
    "Education Level": education,
    "Unemployment Rate": [
        latest[level] for level in education
    ]
})

fig2 = px.bar(
    comparison,
    x="Education Level",
    y="Unemployment Rate",
    title="Unemployment Rate by Education Level",
    color="Education Level",
    labels={
        "Unemployment Rate": "Unemployment Rate (%)"
    }
)

st.plotly_chart(fig2, use_container_width=True)

# Chart 3: Education unemployment gap
st.subheader("Education Unemployment Gap")

gap_data = pd.DataFrame({
    "Date": filtered.index,
    "Gap": (
        filtered["Less than High School"] -
        filtered["Bachelor's or Higher"]
    )
})

fig3 = px.line(
    gap_data,
    x="Date",
    y="Gap",
    title="Unemployment Gap Over Time",
    labels={
        "Gap": "Difference in Percentage Points"
    }
)

st.plotly_chart(fig3, use_container_width=True)

# Chart 4: Total nonfarm employment
st.subheader("Total Nonfarm Employment")

employment_data = filtered.reset_index()

fig4 = px.line(
    employment_data,
    x="date",
    y="Nonfarm Employment",
    title="U.S. Total Nonfarm Employment",
    labels={
        "date": "Year",
        "Nonfarm Employment": "Employment (Thousands)"
    }
)

st.plotly_chart(fig4, use_container_width=True)

# Source and additional information
st.divider()

st.write(
    "Source: U.S. Bureau of Labor Statistics (BLS)"
)

st.write(
    "Education unemployment rates represent adults "
    "aged 25 and older."
)

st.write(
    "Latest data in selected range:",
    filtered.index.max().strftime("%B %Y")
)

st.write(
    "Note: Differences in unemployment rates do not "
    "necessarily mean that education alone causes "
    "differences in employment outcomes."
)

st.info(
    "Data Note: Unemployment data for October 2025 is missing "
    "because the BLS did not collect household survey data "
    "during the federal government shutdown."
)
