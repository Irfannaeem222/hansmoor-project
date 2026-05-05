import numpy as np


class SimilarityService:
    @staticmethod
    def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
        a_norm = np.linalg.norm(a)
        b_norm = np.linalg.norm(b)
        if a_norm == 0 or b_norm == 0:
            return 0.0
        similarity = float(np.dot(a, b) / (a_norm * b_norm))
        return max(min(similarity, 1.0), -1.0)
