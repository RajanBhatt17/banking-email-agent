from fastapi import APIRouter
from apis.mock_database import MOCK_CARDS

router = APIRouter()


@router.get("/validate-card/{card_number}")
def validate_card(card_number: str):

    if card_number in MOCK_CARDS:

        return {
            "status": "VALID"
        }

    return {
        "status": "INVALID"
    }


@router.get("/card-transactions/{card_number}")
def get_card_transactions(card_number: str):

    if card_number not in MOCK_CARDS:

        return {
            "status": "ERROR",
            "message": "Card not found"
        }

    card_data = MOCK_CARDS[card_number]

    return {
        "status": "SUCCESS",
        "card_number": card_number,
        "transactions":
            card_data["transactions"]
    }