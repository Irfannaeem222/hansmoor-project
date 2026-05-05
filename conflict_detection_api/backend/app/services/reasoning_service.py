from app.core.config import get_settings


class ReasoningService:
    def __init__(self) -> None:
        self.settings = get_settings()

    def recommend(self, topics: list[str], alignment: str, retrieved_entries: list[dict]) -> str:
        # If a real API key is configured, this is where an LLM call should happen.
        if self.settings.llm_api_key:
            return (
                "LLM recommendation: balance conflicting goals with staged trade-offs, "
                "scenario modeling, and measurable acceptance criteria."
            )

        topic_text = " vs ".join(topics[:2]) if len(topics) >= 2 else ", ".join(topics) or "identified priorities"
        if alignment == "conflict":
            source_hint = retrieved_entries[0]["title"] if retrieved_entries else "domain practices"
            return f"Conflict detected between {topic_text}. Suggested solution: evaluate trade-offs using {source_hint}."
        return f"No major conflict around {topic_text}. Suggested solution: proceed with current alignment and monitor metrics."
