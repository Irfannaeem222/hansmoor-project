import numpy as np
from sentence_transformers import SentenceTransformer

from app.core.config import get_settings


class EmbeddingService:
    def __init__(self) -> None:
        settings = get_settings()
        self.model = SentenceTransformer(settings.embedding_model_name)

    def encode(self, text: str) -> np.ndarray:
        vector = self.model.encode(text)
        return np.array(vector, dtype=float)
