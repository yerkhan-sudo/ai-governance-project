from app.privacy import mask_pii


def test_email_masked():
    text, found = mask_pii("Write to john@example.com")
    assert "[EMAIL]" in text and "john@example.com" not in text
    assert "EMAIL" in found


def test_phone_masked():
    text, found = mask_pii("Call +123456789 now")
    assert "[PHONE]" in text and "+123456789" not in text
    assert "PHONE" in found


def test_example_from_lab():
    text, _ = mask_pii("My name is John. Contact me at john@example.com or +123456789.")
    assert text == "My name is John. Contact me at [EMAIL] or [PHONE]."


def test_no_pii_unchanged():
    text, found = mask_pii("Hello, how are you?")
    assert text == "Hello, how are you?" and found == []
