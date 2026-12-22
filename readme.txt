# 🚕 NYC Taxi Data Analytics & Business Intelligence Dashboard

An end-to-end data analytics project using **PySpark, Python, Pandas, Streamlit, Plotly, GeoPandas, and Folium** to analyse over 27 million NYC taxi records and uncover transportation trends, revenue patterns, and business insights.

## 📌 Project Overview

This project analyses New York City taxi trip data across three transportation categories:

- Green Taxi
- Yellow Taxi
- High-Volume For-Hire Vehicle (FHVHV)

The project uses PySpark for large-scale data processing and ETL, followed by Pandas and Streamlit to create an interactive business intelligence dashboard.

## 🎯 Project Objectives

- Process large-scale taxi datasets using PySpark.
- Clean and transform raw transportation data.
- Analyse trip demand and travel patterns.
- Identify top pickup and drop-off locations.
- Compare taxi service categories.
- Analyse revenue by geographic location.
- Identify long-distance trips with relatively low fares.
- Present insights through interactive dashboards.

## 🛠️ Technologies Used

| Technology | Application |
|---|---|
| Python | Programming |
| PySpark | Large-scale ETL and data processing |
| Pandas | Data analysis |
| NumPy | Numerical operations |
| Streamlit | Interactive dashboard |
| Plotly | Data visualisation |
| GeoPandas | Geographic data processing |
| Folium | Interactive maps |
| PyArrow | Parquet processing |
| Git & GitHub | Version control |

## 📊 Dataset Information

The project processes three NYC taxi datasets.

| Dataset | Records |
|---|---:|
| Green Taxi | 49,544 |
| Yellow Taxi | 4,366,094 |
| FHVHV | 22,711,570 |
| **Total** | **27,127,208** |

## ⚙️ Data Engineering Workflow

1. Extract taxi datasets.
2. Load datasets using PySpark.
3. Perform data quality checks.
4. Handle missing and invalid values.
5. Standardise schemas across taxi categories.
6. Combine standardised datasets.
7. Perform aggregations and analytical transformations.
8. Store summary datasets in Parquet format.
9. Load summary data into Streamlit using Pandas.

## 📈 Dashboard Features

### 1. Taxi Trip Overview
- Total trips across all taxi categories.
- Taxi category comparison.
- Interactive bar and pie charts.

### 2. Time-Based Analysis
- Daily and monthly trip trends.
- Morning, afternoon, evening, and night demand.

### 3. Payment Analysis
- Payment method distribution.
- Payment category comparison.

### 4. Location Analysis
- Top 10 pickup locations.
- Top 10 drop-off locations.
- Location-based trip comparisons.

### 5. Revenue Analysis
- Revenue by pickup location.
- Top revenue-generating locations.
- Average revenue per trip.
- Green and Yellow taxi comparison.

### 6. Geographic Revenue Heatmap
- NYC taxi zone visualisation.
- 263 geographic zones.
- Revenue distribution using Folium.
- Interactive zone and borough information.

### 7. Business Analysis
- Long-distance, low-fare trip identification.
- Low-fare trip counts by pickup location.
- Revenue and estimated operating cost analysis.
- Low-demand locations and hours.

*Note: Operating cost and profitability analysis requires assumptions because actual operating expense data is not fully available in the taxi datasets.*

## 🏗️ Project Architecture

```text
NYC Taxi Datasets
       |
       v
   PySpark ETL
       |
       v
 Data Cleaning and Transformation
       |
       v
 Analytical Aggregations
       |
       v
  Parquet Summary Files
       |
       v
 Pandas Data Processing
       |
       v
 Streamlit Dashboard
       |
       v
 Plotly Charts and Folium Maps
```

## 📁 Project Structure

```text
pyspark_project/
│
├── green_taxi/
├── yellow_taxi/
├── High-Volume For-Hire Vehicle/
│
└── project/
    └── dashboard/
        ├── app.py
        ├── requirements.txt
        ├── pages/
        │   └── 1_Location_Analysis.py
        │
        ├── taxi_summary/
        ├── daily_summary/
        ├── monthly_summary/
        ├── payment_summary/
        ├── pickup_summary/
        ├── dropoff_summary/
        ├── time_summary/
        ├── location_revenue/
        ├── location_performance/
        ├── low_fare_analysis/
        └── geo_revenue_map.geojson
```

## 🚀 How to Run the Dashboard

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the dashboard folder

```bash
cd project/dashboard
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run Streamlit

```bash
streamlit run app.py
```

## 💡 Key Project Highlights

- Processed more than 27 million taxi records.
- Used PySpark for scalable data transformation.
- Created analytical summary datasets using Parquet.
- Built an interactive multipage Streamlit dashboard.
- Performed geographic analysis across 263 NYC taxi zones.
- Developed location-based revenue and fare analysis.

## 🔮 Future Improvements

- Deploy the dashboard online.
- Add more advanced demand forecasting.
- Improve geographic demand analysis.
- Add date-range and interactive filters.
- Extend business profitability analysis.
- Automate the ETL workflow.

## 👨‍💻 Author

**V. Suyambu**

Data Analytics | Python | SQL | PySpark | Machine Learning

GitHub: YOUR_GITHUB_PROFILE_URL

LinkedIn: YOUR_LINKEDIN_PROFILE_URL

## 📌 Project Status

Completed – Dashboard and analytical development.

