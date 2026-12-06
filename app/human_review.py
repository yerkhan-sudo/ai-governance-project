PENDING_REVIEW = "PENDING_REVIEW"
APPROVED_FOR_AI = "APPROVED_FOR_AI"

REVIEW_MESSAGE = "This request requires human review."

# Conditions that trigger human review (sensitive financial / legal / HR / medical decisions)
TRIGGERS = [
    "loan", "credit", "mortgage", "approve", "refund", "terminate",
    "fire this", "medical", "diagnos", "legal advice", "lawsuit",
    "кредит", "займ", "ипотек", "одобр", "возврат средств", "уволить", "диагноз",
]


def check_review(text: str) -> dict:
    lowered = text.lower()
    matched = [t for t in TRIGGERS if t in lowered]
    if matched:
        return {"status": PENDING_REVIEW, "reason": matched, "message": REVIEW_MESSAGE}
    return {"status": APPROVED_FOR_AI, "reason": [], "message": ""}
