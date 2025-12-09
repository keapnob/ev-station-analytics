# ⚡ EV Station Site Selection Analytics (Thailand)

An end-to-end data engineering pipeline to analyze the distribution of Electric Vehicle (EV) charging stations in Thailand. This project identifies high-potential areas for new station expansion by comparing supply (existing stations) and demand (EV car density & POIs).

![Dashboard Preview](dashboard_screenshot.png)
*(Screenshot of the final Looker Studio Dashboard)*

## 🚀 Project Overview
With the rapid adoption of EVs in Thailand, the infrastructure gap is a growing concern. This project aims to build an automated data pipeline to:
1.  **Ingest** data from multiple sources (APIs, Open Data).
2.  **Centralize** raw data in a Data Lake (Google Cloud Storage).
3.  **Transform** and model data using dbt in a Data Warehouse (BigQuery).
4.  **Visualize** insights for strategic site selection.

## 🏗️ Architecture & Tech Stack

**Pipeline Flow:**
`API/Excel Sources` -> `Python (Extract)` -> `Google Cloud Storage (Load)` -> `BigQuery (Warehouse)` -> `dbt (Transform)` -> `Looker Studio (Visualize)`

* **Cloud Provider:** Google Cloud Platform (GCP)
* **Orchestration & Ingestion:** Python (Pandas, Requests, Google Cloud Client Libs)
* **Data Lake:** Google Cloud Storage (GCS)
* **Data Warehouse:** Google BigQuery
* **Transformation:** dbt (Data Build Tool)
* **Visualization:** Looker Studio
* **Environment:** Docker / Virtualenv

## 📂 Data Sources
1.  **Open Charge Map API:** Real-time data of existing EV charging stations (Locations, Charger types).
2.  **OpenStreetMap (Overpass API):** Locations of interest (Malls, Cafes) in Bangkok.
3.  **Department of Land Transport (DLT):** EV registration statistics (extracted from Open Data Excel files).

## 🛠️ Data Modeling (dbt)
The project follows the **ELT (Extract-Load-Transform)** pattern.
* **Raw Layer:** Raw JSON files loaded directly from GCS.
* **Staging Layer (`stg_ev_stations`):** Cleaned column names, handled missing values, and parsed geo-coordinates.
* **Mart Layer (`mart_province_stats`):** Aggregated data by province to calculate station density and identify under-served areas.

## 📊 Key Insights
* **Supply Distribution:** Visualized cluster maps of charging stations across Thailand.
* **Top Provinces:** Ranked provinces by the number of active stations (e.g., Nakhon Sawan, Chiang Mai).
* **Data Quality:** Handled sparse data from crowdsourced inputs using SQL coalescence strategies.

## 💻 How to Run

### 1. Prerequisites
* Python 3.10+
* Google Cloud Service Account (Storage Admin & BigQuery Admin roles)
* dbt-bigquery adapter

### 2. Setup
```bash
# Clone the repository
git clone [https://github.com/your-username/ev-station-analytics.git](https://github.com/your-username/ev-station-analytics.git)

# Create Virtual Environment
python -m venv venv
source venv/Scripts/activate

# Install dependencies
pip install -r requirements.txt
3. Run Pipeline
# Step 1: Extract data from APIs/Excel
python scripts/extract_osm.py
python scripts/extract_dlt_data.py

# Step 2: Load to Data Lake (GCS)
python scripts/load_to_gcs.py

# Step 3: Load to Data Warehouse (BigQuery)
python scripts/load_to_bq.py
4. Transform Data 
cd my_ev_transform
dbt debug  # Test connection
dbt run    # Execute models