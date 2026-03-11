from models.entities import LoanRequest
from services.validation_service import validate_loan_request
from services.scoring_service import calculate_scoring


def handle_loan_request(user_id: int, amount: float, days: int):

    request = LoanRequest(user_id, amount, days)

    if not validate_loan_request(request):
        return {
            "status": "rejected",
            "reason": "validation_failed"
        }

    scoring = calculate_scoring(user_id, amount)

    if scoring.approved:
        return {
            "status": "approved",
            "score": scoring.score,
            "max_amount": scoring.max_amount
        }

    return {
        "status": "rejected",
        "score": scoring.score,
        "max_amount": scoring.max_amount
    }


if __name__ == "__main__":
    print(handle_loan_request(1, 10000, 14))
    print(handle_loan_request(3, 5000, 10))
    print(handle_loan_request(2, 20000, 30))