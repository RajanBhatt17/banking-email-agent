from fastapi import APIRouter
from apis.mock_database import MOCK_STATEMENTS

router = APIRouter()


@router.get("/statement/{period}")
def get_statement(period: str):

    if period not in MOCK_STATEMENTS:

        return {
            "status": "ERROR",
            "message": "Statement not found"
        }

    statement_file = MOCK_STATEMENTS[period]

    return {
        "status": "SUCCESS",
        "period": period,
        "statement_file": statement_file
    }