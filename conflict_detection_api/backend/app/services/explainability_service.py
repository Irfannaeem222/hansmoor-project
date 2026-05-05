class ExplainabilityService:
    @staticmethod
    def build_topic(topics: list[str]) -> str:
        if len(topics) >= 2:
            return f"{topics[0]} vs {topics[1]}"
        if topics:
            return topics[0]
        return "general architectural priorities"

    def generate(
        self,
        topics: list[str],
        similarity: float,
        contradiction: float,
        severity: str,
    ) -> dict:
        topic = self.build_topic(topics)
        alignment = "conflict" if contradiction >= 0.5 else "aligned"
        confidence = (similarity + (1 - contradiction)) / 2
        explanation = (
            "Conflict detected due to opposing priorities" if alignment == "conflict" else "Inputs are mostly compatible"
        )
        return {
            "topic": topic,
            "alignment": alignment,
            "conflict_severity": severity,
            "explanation": explanation,
            "sources": ["stakeholder inputs", "retrieved domain knowledge"],
            "confidence": round(max(0.0, min(1.0, confidence)), 2),
        }
