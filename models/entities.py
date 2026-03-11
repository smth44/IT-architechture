from dataclasses import dataclass
from typing import Optional


@dataclass
class LoanRequest:
    user_id: int
    amount: float
    period_days: int


@dataclass
class ScoringResult:
    request_id: str
    score: float
    approved: bool
    max_amount: Optional[float] = None