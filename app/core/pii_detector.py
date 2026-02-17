from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional

from app.models.detection import TextDetection
from app.utils.constants import (
    CREDIT_CARD_REGEX,
    EMAIL_REGEX,
    IPV4_REGEX,
    PHONE_REGEX,
    SSN_REGEX,
    WHITELIST_TERMS,
)


@dataclass
class PIIMatch:
    pii_type: str
    value: str
    start: int
    end: int
    confidence: float


class PIIDetector:
    """Detect text-based PII in OCR results.

    On environments where spaCy and its models are available, this can
    optionally use NER for names/addresses. For portability (e.g. Python
    3.13 on Windows), the regex-based detector works without spaCy.
    """

    def __init__(self) -> None:
        # spaCy is optional; try to import it, but continue without NER if missing.
        try:  # pragma: no cover - environment-dependent
            import spacy  # type: ignore[import-not-found]

            self._nlp = spacy.load("en_core_web_lg")
        except Exception:
            self._nlp = None

    def detect_pii_in_text(self, text: str) -> List[PIIMatch]:
        """Run PII detection over a plain text string."""
        lowered = text.lower()
        for term in WHITELIST_TERMS:
            if term in lowered:
                return []

        matches: List[PIIMatch] = []

        for regex, ptype, base_conf in [
            (SSN_REGEX, "ssn", 0.95),
            (CREDIT_CARD_REGEX, "credit_card", 0.9),
            (EMAIL_REGEX, "email", 0.9),
            (PHONE_REGEX, "phone", 0.85),
            (IPV4_REGEX, "ip", 0.8),
        ]:
            for m in regex.finditer(text):
                value = m.group(0)
                matches.append(
                    PIIMatch(
                        pii_type=ptype,
                        value=value,
                        start=m.start(),
                        end=m.end(),
                        confidence=base_conf,
                    )
                )

        # Optional NER for PERSON, GPE, ORG, DATE if spaCy is available.
        if getattr(self, "_nlp", None) is not None:
            doc = self._nlp(text)  # type: ignore[call-arg]
            for ent in doc.ents:
                if ent.label_ in {"PERSON", "GPE", "ORG", "DATE"}:
                    matches.append(
                        PIIMatch(
                            pii_type=ent.label_.lower(),
                            value=ent.text,
                            start=ent.start_char,
                            end=ent.end_char,
                            confidence=0.8,
                        )
                    )

        return matches

    def annotate_detections(self, detections: List[TextDetection]) -> None:
        """Mutate TextDetection objects to tag those that contain PII."""
        for det in detections:
            pii_matches = self.detect_pii_in_text(det.text)
            if not pii_matches:
                continue
            # For now, store only the highest-confidence match on the detection.
            best = max(pii_matches, key=lambda m: m.confidence)
            det.metadata["pii_type"] = best.pii_type
            det.metadata["masked_preview"] = self._mask_value(best)
            det.redaction_style = "blackout"

    def _mask_value(self, match: PIIMatch) -> str:
        value = match.value
        if match.pii_type in {"ssn", "credit_card"} and len(value) >= 4:
            return "X" * (len(value) - 4) + value[-4:]
        if match.pii_type in {"email"}:
            parts = value.split("@")
            if len(parts) == 2:
                return parts[0][0] + "***@" + parts[1]
        if match.pii_type in {"phone"} and len(value) >= 4:
            return "X" * (len(value) - 4) + value[-4:]
        return "***"

