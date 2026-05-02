## `docs/aws_mapping.md`

Add:

```bash
cat > docs/aws_mapping.md <<'EOF'
# AWS Mapping

FactoryOps is developed locally but designed to map cleanly to AWS.

| Local Component | AWS Equivalent | Purpose |
|---|---|---|
| MinIO | Amazon S3 | Data lake storage |
| Airflow | Amazon MWAA | Workflow orchestration |
| PostgreSQL | Amazon RDS PostgreSQL | Structured relational data |
| DynamoDB Local | Amazon DynamoDB | Operational state and alert metadata |
| DuckDB over Parquet | Athena over S3 | Serverless analytics |
| Streamlit | ECS, App Runner, or EC2 | Dashboard hosting |
| Local logs | CloudWatch | Observability |
| Synthetic sensor data | IoT SiteWise / IoT Core | Industrial data ingestion |
| Future ML code | SageMaker | Model training and deployment |

## AWS Design Goals

- use managed services where possible
- separate raw and curated data
- store long-term data in S3
- keep structured operational data in RDS
- use DynamoDB for fast event/state access
- monitor workflows with CloudWatch
- apply least-privilege IAM permissions
EOF