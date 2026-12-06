import re

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"(?<!\w)\+?\d[\d\s\-()]{7,}\d")


def mask_pii(text: str):
    """Mask emails and phone numbers. Returns (masked_text, found_types)."""
    found = []
    if EMAIL_RE.search(text):
        found.append("EMAIL")
        text = EMAIL_RE.sub("[EMAIL]", text)
    if PHONE_RE.search(text):
        found.append("PHONE")
        text = PHONE_RE.sub("[PHONE]", text)
    return text, found
