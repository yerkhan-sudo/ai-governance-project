import json
import os
from datetime import datetime, timezone

LOG_FILE = os.environ.get("AUDIT_LOG_FILE", "audit.log")
SENSITIVE_KEYS = {"password", "api_key", "token", "secret", "authorization"}

EVENT_TYPES = {
    "REQUEST_RECEIVED",
    "PII_MASKED",
    "HUMAN_REVIEW_REQUESTED",
    "AI_RESPONSE_GENERATED",
    "GOVERNANCE_CONTROL_TRIGGERED",
}


def log_event(event_type: str, details: dict | None = None, log_file: str | None = None):
    """Append one JSON line with timestamp and event type. Secrets are dropped."""
    safe = {k: v for k, v in (details or {}).items() if k.lower() not in SENSITIVE_KEYS}
    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event_type": event_type,
        "details": safe,
    }
    with open(log_file or LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
