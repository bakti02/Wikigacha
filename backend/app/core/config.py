from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', extra='ignore')

    app_name: str = 'WikiGacha API'
    database_url: str = 'postgresql://user:pass@localhost:5432/wikigacha'
    redis_url: str = 'redis://localhost:6379/0'

    wikipedia_api_url: str = 'https://en.wikipedia.org/w/api.php'
    wikimedia_api_url: str = 'https://wikimedia.org/api/rest_v1'
    wiki_language: str = 'en'

    secret_key: str = 'change-me'
    algorithm: str = 'HS256'
    access_token_expire_minutes: int = 30

    rate_limit_per_minute: int = 60
    max_card_stat: int = 15000


settings = Settings()
