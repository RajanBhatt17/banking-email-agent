# models/analysis_response.py

from pydantic import BaseModel
from typing import List, Optional


class AnalysisResponse(BaseModel):

    summary: str

    sentiment: str

    intents: List[str]

    account_number: Optional[str] = None

    card_number: Optional[str] = None

    statement_period: Optional[str] = None

    transaction_count: Optional[int] = None