
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Taxi Location Analysis",
    page_icon="🚕",
    layout="wide"
)

BASE_PATH = r"D:\New folder\DS\project\pyspark_project\project\dashboard"

# Load summary files
pickup_summary = pd.read_parquet(BASE_PATH + r"\pickup_summary")
dropoff_summary = pd.read_parquet(BASE_PATH + r"\dropoff_summary")
location_revenue = pd.read_parquet(BASE_PATH + r"\location_revenue")
location_performance = pd.read_parquet(BASE_PATH + r"\location_performance")

#  Prepare pickup and drop-off data
pickup_plot = pickup_summary.rename(
    columns={"PULocationID": "LocationID"}
)

dropoff_plot = dropoff_summary.rename(
    columns={"DOLocationID": "LocationID"}
)

# Page title
st.title("Taxi Location Analysis")

# Taxi selection
selected_taxi = st.selectbox(
    "Select Taxi Type",
    ["Green", "Yellow", "FHVHV"]
)

# Filter pickup and drop-off
filtered_pickup = pickup_plot[
    pickup_plot["taxi_type"] == selected_taxi
]

filtered_dropoff = dropoff_plot[
    dropoff_plot["taxi_type"] == selected_taxi
]

# Pickup and drop-off tables
col1, col2 = st.columns(2)

with col1:
    st.subheader(f"Top 10 {selected_taxi} Pickup Locations")
    st.dataframe(filtered_pickup.head(10), width="stretch", hide_index=True)

with col2:
    st.subheader(f"Top 10 {selected_taxi} Drop-off Locations")
    st.dataframe(filtered_dropoff.head(10), width="stretch", hide_index=True)

# Revenue analysis
st.divider()

st.header("Location Revenue Analysis")

if selected_taxi in ["Green", "Yellow"]:

    filtered_revenue = location_revenue[
        location_revenue["taxi_type"] == selected_taxi
    ]

    top_locations = (
        filtered_revenue
        .sort_values("total_revenue", ascending=False)
        .head(10)
    )
# Top 10 Revenue Locations table
    st.subheader(f"Top 10 Revenue Pickup Locations - {selected_taxi}")

    st.dataframe(top_locations, width="stretch", hide_index=True)
# Revenue bar chart
    fig = px.bar(
        top_locations,
        x="PULocationID",
        y="total_revenue",
        title=f"Top 10 Revenue Pickup Locations - {selected_taxi}",
        labels={
            "PULocationID": "Pickup Location ID",
            "total_revenue": "Total Revenue ($)"
        },
        text_auto=".2s"
    )

    st.plotly_chart(fig, width="stretch")

else:
    st.info("Revenue analysis is currently available for Green and Yellow taxis.")

# Revenue Comparison Heatmap
import geopandas as gpd
import folium
from streamlit_folium import st_folium

st.divider()
st.header("NYC Geographic Revenue Heatmap")

# Load geographic revenue data
geo_path = "geo_revenue_map.geojson"

gdf = gpd.read_file(geo_path)

# Create map
m = folium.Map(
    location=[40.7128, -74.0060],
    zoom_start=10,
    tiles="CartoDB positron"
)

# Add revenue zones
folium.Choropleth(
    geo_data=gdf,
    data=gdf,
    columns=["locationid", "total_revenue"],
    key_on="feature.properties.locationid",
    fill_color="YlOrRd",
    fill_opacity=0.7,
    line_opacity=0.3,
    legend_name="Total Revenue (USD)"
).add_to(m)

# Add zone information on hover
folium.GeoJson(
    gdf,
    tooltip=folium.GeoJsonTooltip(
        fields=["zone", "borough", "total_revenue"],
        aliases=["Zone:", "Borough:", "Revenue (USD):"]
    )
).add_to(m)

# Display map
st_folium(m, width=None, height=650)