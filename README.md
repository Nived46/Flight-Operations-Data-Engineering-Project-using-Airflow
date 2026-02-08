# Flight-Operations-Data-Engineering-Project-using-Airflow

# ✈️ Flight Operations Analytics Pipeline

## Overview
This project builds an end-to-end data pipeline to analyze global flight operations,
focusing on traffic volume, grounded flights, and airspace efficiency.

## Architecture
- Data Source API
- Apache Airflow for orchestration
- Snowflake for data warehousing
- SQL-based transformations
- Dashboard for KPI visualization



## Data Pipeline
1. Ingest raw flight data from API
2. Store raw data in Snowflake
3. Clean and transform data
4. Create business-ready KPIs
5. Visualize insights via dashboard

## Key Metrics
- Total flights by country
- % of flights on ground
- Weighted average velocity
- Active vs grounded flights

## Tech Stack
- Python
- Apache Airflow
- Snowflake
- SQL
- Visualization Tool (Power BI / Tableau / etc.)

## Example KPI Query
```sql
SELECT
  ORIGIN_COUNTRY,
  SUM(ON_GROUND) * 100.0 / NULLIF(SUM(TOTAL_FLIGHTS), 0) AS pct_on_ground
FROM FLIGHT_KPIS
GROUP BY ORIGIN_COUNTRY;
