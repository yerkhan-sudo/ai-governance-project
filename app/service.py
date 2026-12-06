"""Governed request handler: PII masking -> human review -> AI -> audit log."""
from app.privacy import mask_pii
from app.human_review import check_review, PENDING_REVIEW
from app.audit_logger import log_event


def _stub_reply(text: str) -> str:
    return f"Thank you for your message. (stub reply to: {text})"


def handle_message(user_text: str, generate=_stub_reply) -> dict:
    """`generate` is the function that calls the AI model (e.g. ai_bot_response in main.py)."""
    log_event("REQUEST_RECEIVED", {"length": len(user_text)})

    masked, found = mask_pii(user_text)
    if found:
        log_event("PII_MASKED", {"types": found})
        log_event("GOVERNANCE_CONTROL_TRIGGERED", {"control": "PII_PROTECTION"})

    review = check_review(masked)
    if review["status"] == PENDING_REVIEW:
        log_event("HUMAN_REVIEW_REQUESTED", {"reason": review["reason"]})
        log_event("GOVERNANCE_CONTROL_TRIGGERED", {"control": "HUMAN_OVERSIGHT"})
        return {"status": PENDING_REVIEW, "reply": review["message"]}

    reply = generate(masked)  # only masked text reaches the AI model
    log_event("AI_RESPONSE_GENERATED", {"length": len(reply)})
    return {"status": "OK", "reply": reply + "\n\n(AI-generated response)"}


if __name__ == "__main__":
    for msg in [
        "My name is John. Contact me at john@example.com or +123456789.",
        "Should this customer receive a loan?",
        "What are your working hours?",
    ]:
        print(">>", msg)
        print(handle_message(msg), "\n")
