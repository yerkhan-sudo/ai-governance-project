import json
from app.audit_logger import log_event


def read(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f]


def test_event_has_timestamp_and_type(tmp_path):
    f = str(tmp_path / "a.log")
    log_event("REQUEST_RECEIVED", {"length": 10}, log_file=f)
    e = read(f)[0]
    assert e["event_type"] == "REQUEST_RECEIVED" and "timestamp" in e


def test_all_required_events(tmp_path):
    f = str(tmp_path / "a.log")
    types = ["REQUEST_RECEIVED", "PII_MASKED", "HUMAN_REVIEW_REQUESTED",
             "AI_RESPONSE_GENERATED", "GOVERNANCE_CONTROL_TRIGGERED"]
    for t in types:
        log_event(t, log_file=f)
    assert [e["event_type"] for e in read(f)] == types


def test_secrets_not_stored(tmp_path):
    f = str(tmp_path / "a.log")
    log_event("REQUEST_RECEIVED", {"api_key": "sk-123", "password": "x", "ok": 1}, log_file=f)
    content = open(f, encoding="utf-8").read()
    assert "sk-123" not in content and "password" not in content
