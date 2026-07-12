import pydantic
import pydantic_settings


class PostgresSettings(pydantic_settings.BaseSettings):
    model_config = pydantic_settings.SettingsConfigDict(env_prefix="POSTGRES_")
    username: pydantic.StrictStr
    password: pydantic.SecretStr
    host: pydantic.StrictStr
    port: pydantic.PositiveInt
