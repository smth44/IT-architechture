from models.entities import LoanRequest


def validate_loan_request(request: LoanRequest) -> bool:


    if request.amount <= 0 or request.amount > 30000:
        return False

    if request.period_days <= 0 or request.period_days > 30:
        return False

    if request.user_id <= 0:
        return False

    return True