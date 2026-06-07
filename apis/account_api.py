from fastapi import APIRouter
from apis.mock_database import MOCK_ACCOUNTS

router = APIRouter()


@router.get("/validate-account/{account_number}")
def validate_account(account_number: str):

    if account_number in MOCK_ACCOUNTS:

        return {
            "status": "VALID",
            "customer_name":
                MOCK_ACCOUNTS[account_number]["customer_name"]
        }

    return {
        "status": "INVALID"
    }


@router.get("/account-balance/{account_number}")
def get_account_balance(account_number: str):

    if account_number not in MOCK_ACCOUNTS:

        return {
            "status": "ERROR",
            "message": "Account not found"
        }

    account_data = MOCK_ACCOUNTS[account_number]

    return {
        "status": "SUCCESS",
        "account_number": account_number,
        "customer_name": account_data["customer_name"],
        "balance": account_data["balance"]
    }