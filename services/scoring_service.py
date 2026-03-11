import csv
import uuid
from models.entities import ScoringResult


def calculate_scoring(user_id: int, request_amount: float) -> ScoringResult:
    """Имитация работы ML модели для скоринга."""

    income = 0
    outcome = 0

    with open("transactions_history.csv", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if int(row["user_id"]) == user_id:

                amount = float(row["amount"])

                if row["type"] == "income":
                    income += amount
                else:
                    outcome += amount

    turnover = income + outcome

  
    score = min(100, turnover / 1000)

    max_amount = income * 0.2

    approved = score > 70 and request_amount <= max_amount

    return ScoringResult(
        request_id=str(uuid.uuid4()),
        score=score,
        approved=approved,
        max_amount=max_amount
    )