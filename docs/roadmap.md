cat > docs/roadmap.md <<'EOF'
# FactoryOps Roadmap

## Phase 0: Project Foundation - OK

Set up the repository, Python project, documentation, environment configuration, and base structure.

## Phase 1: Local Infrastructure

Create Docker Compose services for Airflow, PostgreSQL, MinIO, DynamoDB Local, and Streamlit.

## Phase 2: Data Generation

Implement synthetic factory data generation.

## Phase 3: Storage Layer

Create repositories for object storage, PostgreSQL, and DynamoDB Local.

## Phase 4: Raw Ingestion Pipeline

Create the first Airflow DAG to ingest raw datasets and generated data.

## Phase 5: Transformation Pipeline

Clean, standardize, and transform raw data into curated datasets.

## Phase 6: KPI Layer

Calculate OEE, availability, performance, quality rate, downtime, defect rate, and energy cost.

## Phase 7: Dashboard

Build a Streamlit dashboard for factory analytics.

## Phase 8: Data Quality

Add validation checks and reports.

## Phase 9: Anomaly Detection

Detect abnormal machine behavior and quality issues.

## Phase 10: AWS Architecture

Document how the local system maps to AWS.

## Phase 11: Testing and Code Quality

Add automated tests, linting, formatting, and type checking.

## Phase 12: Portfolio Polish

Add screenshots, diagrams, README improvements, and final documentation.
EOF