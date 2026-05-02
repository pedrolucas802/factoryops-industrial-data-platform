from factoryops.config.settings import get_settings


def test_settings_load_project_name() -> None:
    settings = get_settings()

    assert settings.project_name == "factoryops"


def test_postgres_url_is_built() -> None:
    settings = get_settings()

    assert settings.postgres_url.startswith("postgresql+psycopg2://")
    assert settings.postgres_db in settings.postgres_url
