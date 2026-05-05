from functools import lru_cache
from pydantic import BaseModel


class Settings(BaseModel):
    embedding_model_name: str = "sentence-transformers/all-mpnet-base-v2"
    nli_model_name: str = "roberta-large-mnli"
    data_path: str = "backend/data/data.json"
    dashboard_data_path: str = "backend/data/dashboard_data.json"
    llm_api_key: str | None = None


@lru_cache
def get_settings() -> Settings:
    return Settings()
