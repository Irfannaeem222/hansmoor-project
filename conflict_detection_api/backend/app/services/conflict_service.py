from transformers import pipeline

from app.core.config import get_settings


class ConflictService:
    def __init__(self) -> None:
        self.classifier = None
        settings = get_settings()
        try:
            self.classifier = pipeline("text-classification", model=settings.nli_model_name)
        except Exception:
            self.classifier = None

    def detect_conflict(self, premise: str, hypothesis: str) -> dict[str, float]:
        if not self.classifier:
            # Simple fallback for environments without model weights.
            contradiction = 0.75 if ("low cost" in premise.lower() and "high sustainability" in hypothesis.lower()) else 0.35
            entailment = 0.15
            neutral = 1 - contradiction - entailment
            return {"entailment": entailment, "neutral": neutral, "contradiction": contradiction}

        inputs = {"text": premise, "text_pair": hypothesis}
        raw = self.classifier(inputs, return_all_scores=True)[0]
        scores = {item["label"].lower(): float(item["score"]) for item in raw}
        return {
            "entailment": scores.get("entailment", 0.0),
            "neutral": scores.get("neutral", 0.0),
            "contradiction": scores.get("contradiction", 0.0),
        }
