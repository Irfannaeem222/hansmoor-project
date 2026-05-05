from fastapi import APIRouter, Request

from app.models.schemas import ChatRequest, ChatResponse, ConflictResult, StoredInsight
from app.services.nlp_service import NLPService
from app.services.embedding_service import EmbeddingService
from app.services.similarity_service import SimilarityService
from app.services.conflict_service import ConflictService
from app.services.scoring_service import ScoringService
from app.services.retrieval_service import RetrievalService
from app.services.reasoning_service import ReasoningService
from app.services.explainability_service import ExplainabilityService

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("", response_model=ChatResponse)
def chat(payload: ChatRequest, request: Request) -> ChatResponse:
    services = request.app.state.services
    nlp_service: NLPService = services["nlp"]
    embedding_service: EmbeddingService = services["embedding"]
    similarity_service: SimilarityService = services["similarity"]
    conflict_service: ConflictService = services["conflict"]
    scoring_service: ScoringService = services["scoring"]
    retrieval_service: RetrievalService = services["retrieval"]
    reasoning_service: ReasoningService = services["reasoning"]
    explainability_service: ExplainabilityService = services["explainability"]

    # 1) NLP
    nlp_result = nlp_service.analyze(payload.message)

    # 2) Embeddings
    input_embedding = embedding_service.encode(payload.message)
    topic_text = ", ".join(nlp_result.topics)
    topic_embedding = embedding_service.encode(topic_text or payload.message)

    # 3) Similarity
    similarity = similarity_service.cosine_similarity(input_embedding, topic_embedding)

    # 4) NLI conflict detection
    nli_scores = conflict_service.detect_conflict(payload.message, topic_text or payload.message)

    # 5) Conflict scoring
    p_weight = scoring_service.priority_weight(nlp_result.intent, nlp_result.ambiguity)
    scoring = scoring_service.compute_score(
        contradiction=nli_scores["contradiction"],
        similarity=similarity,
        priority_weight=p_weight,
    )

    # 6) Retrieval
    retrieved = retrieval_service.retrieve_top_k(payload.message, k=3)

    # 7) AI reasoning
    explainability = explainability_service.generate(
        topics=nlp_result.topics,
        similarity=similarity,
        contradiction=nli_scores["contradiction"],
        severity=scoring.severity,
    )
    recommendation = reasoning_service.recommend(
        topics=nlp_result.topics,
        alignment=explainability["alignment"],
        retrieved_entries=retrieved,
    )

    # 8) Explainability -> final output
    response = ChatResponse(
        topic=explainability["topic"],
        alignment=explainability["alignment"],
        conflict=ConflictResult(status=explainability["alignment"] == "conflict", severity=scoring.severity),
        recommendation=recommendation,
        confidence=explainability["confidence"],
        sources=explainability["sources"],
        explanation=explainability["explanation"],
    )

    insight = StoredInsight(
        role=payload.role,
        message=payload.message,
        response=response,
        pipeline_debug={
            "nlp": nlp_result.__dict__,
            "similarity": similarity,
            "nli_scores": nli_scores,
            "score": scoring.score,
            "retrieved": retrieved,
        },
    )
    request.app.state.insights.append(insight.model_dump())
    if response.conflict.status:
        request.app.state.notifications.append(
            {
                "role": payload.role,
                "topic": response.topic,
                "severity": response.conflict.severity,
                "message": f"Conflict flagged for topic '{response.topic}'",
            }
        )

    return response
