from dataclasses import dataclass


@dataclass
class ScoringResult:
    score: float
    severity: str


class ScoringService:
    @staticmethod
    def priority_weight(intent: str, ambiguity_terms: list[str]) -> float:
        base = {"requirement": 0.9, "constraint": 0.8, "preference": 0.5}.get(intent, 0.5)
        penalty = min(0.2, len(ambiguity_terms) * 0.05)
        return max(0.0, min(1.0, base - penalty))

    def compute_score(self, contradiction: float, similarity: float, priority_weight: float) -> ScoringResult:
        score = 0.5 * contradiction + 0.3 * (1 - similarity) + 0.2 * priority_weight
        if score >= 0.67:
            severity = "High"
        elif score >= 0.34:
            severity = "Medium"
        else:
            severity = "Low"
        return ScoringResult(score=score, severity=severity)
