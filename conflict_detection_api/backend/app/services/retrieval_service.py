import json
from pathlib import Path

import numpy as np

from app.core.config import get_settings
from app.services.embedding_service import EmbeddingService
from app.services.similarity_service import SimilarityService


class RetrievalService:
    def __init__(self, embedding_service: EmbeddingService, similarity_service: SimilarityService) -> None:
        self.embedding_service = embedding_service
        self.similarity_service = similarity_service
        self.entries: list[dict] = []
        self.embeddings: list[np.ndarray] = []
        self._load_data()

    def _load_data(self) -> None:
        path = Path(get_settings().data_path)
        with path.open("r", encoding="utf-8") as f:
            self.entries = json.load(f)

        self.embeddings = [
            self.embedding_service.encode(f"{item.get('title', '')}. {item.get('content', '')}") for item in self.entries
        ]

    def retrieve_top_k(self, query: str, k: int = 3) -> list[dict]:
        query_vec = self.embedding_service.encode(query)
        scored = []
        for idx, vector in enumerate(self.embeddings):
            sim = self.similarity_service.cosine_similarity(query_vec, vector)
            scored.append((sim, self.entries[idx]))
        scored.sort(key=lambda x: x[0], reverse=True)
        return [item for _, item in scored[:k]]
