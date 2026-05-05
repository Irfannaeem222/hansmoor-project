from fastapi import FastAPI

from app.routes.chat import router as chat_router
from app.routes.insights import router as insights_router
from app.routes.notifications import router as notifications_router
from app.routes.dashboard import router as dashboard_router
from app.services.nlp_service import NLPService
from app.services.embedding_service import EmbeddingService
from app.services.similarity_service import SimilarityService
from app.services.conflict_service import ConflictService
from app.services.scoring_service import ScoringService
from app.services.retrieval_service import RetrievalService
from app.services.reasoning_service import ReasoningService
from app.services.explainability_service import ExplainabilityService

app = FastAPI(title="AI Architectural Decision Support API", version="1.0.0")


@app.on_event("startup")
def startup_event() -> None:
    nlp = NLPService()
    embedding = EmbeddingService()
    similarity = SimilarityService()
    conflict = ConflictService()
    scoring = ScoringService()
    retrieval = RetrievalService(embedding_service=embedding, similarity_service=similarity)
    reasoning = ReasoningService()
    explainability = ExplainabilityService()

    app.state.services = {
        "nlp": nlp,
        "embedding": embedding,
        "similarity": similarity,
        "conflict": conflict,
        "scoring": scoring,
        "retrieval": retrieval,
        "reasoning": reasoning,
        "explainability": explainability,
    }
    app.state.insights = []
    app.state.notifications = []


app.include_router(chat_router)
app.include_router(insights_router)
app.include_router(notifications_router)
app.include_router(dashboard_router)
