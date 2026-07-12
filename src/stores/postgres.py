from sqlalchemy import Engine, create_engine
from sqlalchemy.orm import Session, sessionmaker

from env import PostgresSettings


class PostgresConnector:
    _application_name = "hello-world-web-server"
    _database_name = "hello-world"
    _engine: Engine | None = None
    _connection_url_template = (
        "postgresql+psycopg2://{user}:{password}@{host}:{port}/{database_name}"
    )

    @classmethod
    def get_session_maker(cls) -> sessionmaker[Session]:
        postgres_settings = PostgresSettings()

        connection_url = cls._connection_url_template.format(
            user=postgres_settings.username,
            password=postgres_settings.password.get_secret_value(),
            host=postgres_settings.host,
            port=postgres_settings.port,
            database_name=cls._database_name,
        )
        if cls._engine is None:
            cls._engine = create_engine(
                url=connection_url,
                connect_args={
                    "application_name": cls._application_name,
                    "connect_timeout": 5,
                },
                pool_pre_ping=True,
                pool_use_lifo=True,
                pool_size=3,
                pool_timeout=10,
                pool_recycle=3600,
                isolation_level="READ_COMMITTED",
            )

        return sessionmaker(
            bind=cls._engine,
            autoflush=False,
            autobegin=True,
        )
