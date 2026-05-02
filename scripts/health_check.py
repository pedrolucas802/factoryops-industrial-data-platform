from factoryops.common.logging import get_logger
from factoryops.config.settings import get_settings


def main() -> None:
    logger = get_logger(__name__)
    settings = get_settings()

    logger.info("FactoryOps health check started")
    logger.info("Project name: %s", settings.project_name)
    logger.info("Environment: %s", settings.environment)
    logger.info("PostgreSQL URL: %s", settings.postgres_url)
    logger.info("MinIO endpoint: %s", settings.minio_endpoint)
    logger.info("DynamoDB endpoint: %s", settings.dynamodb_endpoint)
    logger.info("FactoryOps health check completed")


if __name__ == "__main__":
    main()
