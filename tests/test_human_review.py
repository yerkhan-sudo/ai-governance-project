from app.human_review import check_review, PENDING_REVIEW, APPROVED_FOR_AI


def test_loan_goes_to_review():
    r = check_review("Should this customer receive a loan?")
    assert r["status"] == PENDING_REVIEW
    assert r["message"] == "This request requires human review."


def test_russian_trigger():
    assert check_review("Одобрить кредит клиенту?")["status"] == PENDING_REVIEW


def test_normal_request_not_reviewed():
    assert check_review("What are your working hours?")["status"] == APPROVED_FOR_AI
