# Architecture

## Local Development Architecture

![FactoryOps architecture](assets/architecture.svg)

The same flow in plain text:

```text
Kaggle datasets + synthetic generator
        |
        v
Airflow DAGs
        |
        v
MinIO raw/bronze/silver/gold buckets
        |
        +------> PostgreSQL curated tables
        |
        +------> DynamoDB Local alert/state tables
        |
        +------> DuckDB analytics over Parquet
        |
        v
Streamlit dashboard