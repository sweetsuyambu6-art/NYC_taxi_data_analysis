
import streamlit as st
from pyspark.sql import SparkSession
import plotly.express as px
import pandas as pd
spark=SparkSession.builder.appName("try").getOrCreate()

# Page settings
st.set_page_config(
    page_title="NYC Taxi Analytics",
    page_icon="🚕",
    layout="wide"
)
st.title("NYC Taxi Analytics Dashboard")
# Description
st.write("Explore NYC taxi trip data using interactive analytics.")
 
yellow_clean=spark.read.parquet(r"D:\New folder\DS\project\pyspark_project\yellow_taxi")
green_clean=spark.read.parquet(r"D:\New folder\DS\project\pyspark_project\green_taxi")
fhvhv_clean=spark.read.parquet(r"D:\New folder\DS\project\pyspark_project\High-Volume For-Hire Vehicle")
combined_df=spark.read.parquet(r"D:\New folder\DS\project\pyspark_project\combined")

# Main section
st.subheader("Taxi Trip Overview")

st.info("Our taxi analytics dashboard is under development.")

# KPI Cards

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Trips", "27.1M")
col2.metric("Green Trips", "49.5K")
col3.metric("Yellow Trips", "4.36M")
col4.metric("FHVHV Trips", "22.7M")


# Taxi trip data
taxi_data = pd.DataFrame({
    "Taxi Type": ["Green", "Yellow", "FHVHV"],
    "Total Trips": [49544, 4366094, 22711570]
})

# Sidebar filter
st.sidebar.title("Dashboard Filters")

selected_taxi = st.sidebar.selectbox(
    "Select Taxi Type",
    ["All", "Green", "Yellow", "FHVHV"]
)
from pathlib import Path

BASE_PATH = Path(r"D:\New folder\DS\project\pyspark_project")

taxi_summary = pd.read_parquet(
    BASE_PATH / "project" / "dashboard" / "taxi_summary"
)
daily_summary = pd.read_parquet(
    BASE_PATH / "project" / "dashboard" / "daily_summary"
)
payment_summary = pd.read_parquet(
    BASE_PATH / "project" / "dashboard" / "payment_summary"
)
pickup_summary = pd.read_parquet(
    BASE_PATH / "project" / "dashboard" / "pickup_summary"
)
dropoff_summary = pd.read_parquet(
    BASE_PATH / "project" / "dashboard" / "dropoff_summary"
)
time_summary = pd.read_parquet(
    BASE_PATH / "project" / "dashboard" / "time_summary"
)
pickup_summary = pd.read_parquet(
    BASE_PATH / "project" / "dashboard" / "pickup_summary"
)
dropoff_summary = pd.read_parquet(
    BASE_PATH / "project" / "dashboard" / "dropoff_summary"
)
low_fare_analysis = pd.read_parquet(
    BASE_PATH / "project" / "dashboard" / "low_fare_analysis"
)
# Create bar and line chart
col1, col2 = st.columns(2)

# Bar chart in the first column
with col1:
    st.subheader("Trips by Taxi Type")

    bar_fig = px.bar(
        taxi_summary,
        x="taxi_type",
        y="count",
        title="Total Trips by Taxi Type"
    )

    st.plotly_chart(bar_fig, use_container_width=True)

with col2:
    pie_fig = px.pie(
        taxi_summary,
        names="taxi_type",
        values="count",
        title="Trips by Taxi Type"
    )
    st.plotly_chart(pie_fig, use_container_width=True)

# Pickup and Drop-off charts
col1, col2 = st.columns(2)

# Rename columns
pickup_plot = pickup_summary.rename(
    columns={"PULocationID": "LocationID"}
).copy()

dropoff_plot = dropoff_summary.rename(
    columns={"DOLocationID": "LocationID"}
).copy()

# Add category
pickup_plot["location_type"] = "Pickup"
dropoff_plot["location_type"] = "Drop-off"

# Combine both datasets
location_data = pd.concat(
    [pickup_plot, dropoff_plot],
    ignore_index=True
)
# Create grouped bar chart
fig = px.bar(
    location_data,
    x="LocationID",
    y="count",
    color="location_type",
    barmode="group",
    title="Top Pickup vs Drop-off Locations",
    text="LocationID",
    labels={
        "LocationID": "Location ID",
        "count": "Total Trips",
        "location_type": "Trip Type"
    }
)

fig.update_traces(
    textposition="outside",
    textfont_size=11
)

fig.update_layout(
    xaxis_title="Location ID",
    yaxis_title="Total Trips",
    uniformtext_minsize=9,
    uniformtext_mode="hide"
)

st.plotly_chart(fig, use_container_width=True)

st.header("Taxi Trip Distribution")
# pie chart in the second column
col1, col2 = st.columns(2)

# Time of day pie chart
with col1:
    st.subheader("Trips by Time of Day")

    time_fig = px.pie(
        time_summary,
        names="time_period",
        values="count",
        title="Trip Distribution by Time of Day"
    )

    st.plotly_chart(time_fig, use_container_width=True)


# Payment type pie chart
with col2:
    st.subheader("Trips by Payment Type")

    payment_fig = px.pie(
        payment_summary,
        names="payment_method",
        values="count",
        title="Trip Distribution by Payment Type",
        hole=0.4
    )

    st.plotly_chart(payment_fig, use_container_width=True)

st.divider()
st.header("Long-Distance, Low-Fare Analysis")

st.metric(
    "Low-Fare Trips",
    f"{low_fare_analysis['low_fare_trip_count'].sum():,}"
)

fig = px.bar(
    low_fare_analysis.head(15),
    x="PULocationID",
    y="low_fare_trip_count",
    color="taxi_type",
    barmode="group",
    title="Pickup Locations with Long-Distance, Low-Fare Trips"
)

st.plotly_chart(fig, width="stretch")

st.dataframe(
    low_fare_analysis,
    width="stretch",
    hide_index=True
)