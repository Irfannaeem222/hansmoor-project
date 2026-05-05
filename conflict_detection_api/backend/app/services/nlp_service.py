import re
from dataclasses import dataclass

import spacy


VAGUE_TERMS = {"better", "faster", "efficient", "optimized", "cheap", "high quality"}


@dataclass
class NLPResult:
    topics: list[str]
    intent: str
    ambiguity: list[str]


class NLPService:
    def __init__(self) -> None:
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except Exception:
            self.nlp = spacy.blank("en")

    def analyze(self, text: str) -> NLPResult:
        doc = self.nlp(text)

        topics = [token.lemma_.lower() for token in doc if token.pos_ in {"NOUN", "ADJ"} and token.is_alpha]
        if not topics:
            topics = [token.text.lower() for token in doc if token.is_alpha][:3]

        lowered = text.lower()
        intent = "preference"
        if re.search(r"\b(must|shall|required|requirement|need to)\b", lowered):
            intent = "requirement"
        elif re.search(r"\b(limit|constraint|cannot|max|min|budget|deadline)\b", lowered):
            intent = "constraint"

        ambiguity = sorted([term for term in VAGUE_TERMS if term in lowered])
        return NLPResult(topics=topics, intent=intent, ambiguity=ambiguity)
